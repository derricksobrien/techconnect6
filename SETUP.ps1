param(
    [string]$ResourceGroupName = "techconnect-rg",
    [string]$Location = "eastus",
    [string]$SearchSku = "standard",
    [string]$EnvironmentFile = ".env"
)

Write-Host "╔════════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║    TechConnect6 - Self-Serve RAG Setup                        ║" -ForegroundColor Cyan
Write-Host "║    Automated Azure Resource & Configuration Creation         ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host ""

# ============================================================================
# Phase 1: Validate Prerequisites
# ============================================================================
Write-Host "[1/6] 🔍 Checking prerequisites..." -ForegroundColor Yellow

$requiredCmds = @("az", "python", "pip")
foreach ($cmd in $requiredCmds) {
    if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) {
        Write-Host "❌ '$cmd' not found. Please install it first." -ForegroundColor Red
        exit 1
    }
}

# Check Azure login
try {
    $account = az account show --query "name" -o tsv 2>$null
    if (-not $account) {
        Write-Host "❌ Not logged into Azure. Run: az login" -ForegroundColor Red
        exit 1
    }
    Write-Host "✅ Azure CLI authenticated as: $account" -ForegroundColor Green
} catch {
    Write-Host "❌ Azure login failed" -ForegroundColor Red
    exit 1
}

Write-Host ""

# ============================================================================
# Phase 2: Create Resource Group (if needed)
# ============================================================================
Write-Host "[2/6] 📦 Setting up Azure resources..." -ForegroundColor Yellow

$rgExists = az group exists --name $ResourceGroupName -o tsv
if ($rgExists -eq "false") {
    Write-Host "   Creating resource group: $ResourceGroupName"
    az group create --name $ResourceGroupName --location $Location | Out-Null
}
Write-Host "✅ Resource group ready: $ResourceGroupName" -ForegroundColor Green
Write-Host ""

# ============================================================================
# Phase 3: Create Azure AI Search Service
# ============================================================================
Write-Host "[3/6] 🔍 Creating Azure AI Search..." -ForegroundColor Yellow

$searchName = "search-$(Get-Random -Minimum 10000 -Maximum 99999)"
Write-Host "   Creating search service: $searchName (this takes ~1-2 min)"

$searchResult = az search service create `
    --name $searchName `
    --resource-group $ResourceGroupName `
    --sku $SearchSku `
    --location $Location `
    --query "properties.replicaCount" -o tsv 2>&1

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Search service creation failed. Trying alternate name..." -ForegroundColor Red
    $searchName = "search-$(Get-Random -Minimum 100000 -Maximum 999999)"
    $searchResult = az search service create `
        --name $searchName `
        --resource-group $ResourceGroupName `
        --sku $SearchSku `
        --location $Location `
        --query "properties.replicaCount" -o tsv
}

$searchEndpoint = "https://$searchName.search.windows.net"
$searchKey = az search admin-key show `
    --service-name $searchName `
    --resource-group $ResourceGroupName `
    --query "primaryKey" -o tsv

Write-Host "✅ Azure AI Search created" -ForegroundColor Green
Write-Host "   Service: $searchName" -ForegroundColor Gray
Write-Host "   Endpoint: $searchEndpoint" -ForegroundColor Gray
Write-Host ""

# ============================================================================
# Phase 4: Get/Create Azure OpenAI Resources
# ============================================================================
Write-Host "[4/6] 🤖 Checking Azure OpenAI..." -ForegroundColor Yellow

# Check if user already has AOAI resources (check from .env if exists)
if (Test-Path $EnvironmentFile) {
    $existingEnv = Get-Content $EnvironmentFile | Select-String "^AOAI_"
    if ($existingEnv) {
        Write-Host "   Found existing Azure OpenAI configuration in $EnvironmentFile" -ForegroundColor Yellow
        $useExisting = Read-Host "   Use existing Azure OpenAI? (y/n)"
        
        if ($useExisting -eq "y" -or $useExisting -eq "Y") {
            $aoaiEndpoint = (Get-Content $EnvironmentFile | Select-String "AOAI_ENDPOINT=").ToString().Split("=")[1]
            $aoaiKey = (Get-Content $EnvironmentFile | Select-String "AOAI_API_KEY=").ToString().Split("=")[1]
            $aoaiDeployment = (Get-Content $EnvironmentFile | Select-String "AOAI_DEPLOYMENT=").ToString().Split("=")[1]
            
            Write-Host "✅ Using existing Azure OpenAI:" -ForegroundColor Green
            Write-Host "   Endpoint: $aoaiEndpoint" -ForegroundColor Gray
            Write-Host "   Deployment: $aoaiDeployment" -ForegroundColor Gray
        }
    }
}

# If not using existing, prompt for AOAI details
if (-not $aoaiEndpoint) {
    Write-Host ""
    Write-Host "⚠️  Azure OpenAI Setup Required" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "   You need an Azure OpenAI resource with a GPT-4 (or 4o) deployment."
    Write-Host "   Steps:"
    Write-Host "   1. Go to https://portal.azure.com"
    Write-Host "   2. Search for 'Azure OpenAI' → Create new resource"
    Write-Host "   3. Create a GPT-4 deployment (e.g., 'gpt4-deployment')"
    Write-Host "   4. Copy the endpoint URL and API key below"
    Write-Host ""
    
    $aoaiEndpoint = Read-Host "   Enter Azure OpenAI endpoint (https://xxx.openai.azure.com)"
    $aoaiKey = Read-Host "   Enter Azure OpenAI API key"
    $aoaiDeployment = Read-Host "   Enter Azure OpenAI deployment name (e.g., gpt4-deployment)"
    
    # Validate connection
    Write-Host "   Testing Azure OpenAI connection..." -ForegroundColor Yellow
    try {
        $testBody = @{
            messages = @(@{ role = "user"; content = "test" })
            max_tokens = 50
        } | ConvertTo-Json
        
        $response = Invoke-RestMethod `
            -Uri "$($aoaiEndpoint)openai/deployments/$aoaiDeployment/chat/completions?api-version=2024-10-21" `
            -Method Post `
            -Headers @{ "api-key" = $aoaiKey; "Content-Type" = "application/json" } `
            -Body $testBody `
            -TimeoutSec 10
        
        Write-Host "✅ Azure OpenAI connection verified" -ForegroundColor Green
    } catch {
        Write-Host "❌ Connection test failed. Check your endpoint, key, and deployment name." -ForegroundColor Red
        Write-Host "   Error: $($_.Exception.Message)" -ForegroundColor Red
        exit 1
    }
}

Write-Host ""

# ============================================================================
# Phase 5: Create .env File
# ============================================================================
Write-Host "[5/6] 📝 Creating configuration file..." -ForegroundColor Yellow

$envContent = @"
# Azure OpenAI Configuration
AOAI_ENDPOINT=$aoaiEndpoint
AOAI_API_KEY=$aoaiKey
AOAI_DEPLOYMENT=$aoaiDeployment
AOAI_API_VERSION=2024-10-21

# Azure AI Search Configuration
SEARCH_ENDPOINT=$searchEndpoint
SEARCH_API_KEY=$searchKey
SEARCH_INDEX=techconnect-index

# Scraper Configuration
SCRAPER_TIMEOUT=30000
SCRAPER_MAX_PAGES=100

# Documentation URLs - Update these with your own docs!
TARGET_URLS=https://github.com/microsoft/Solution-Accelerators,https://aka.ms/csaGoldStandards
"@

Set-Content -Path $EnvironmentFile -Value $envContent -Encoding UTF8
Write-Host "✅ Configuration file created: $EnvironmentFile" -ForegroundColor Green
Write-Host ""

# ============================================================================
# Phase 6: Setup Python Environment
# ============================================================================
Write-Host "[6/6] 🐍 Setting up Python environment..." -ForegroundColor Yellow

# Check if venv exists
if (-not (Test-Path ".\venv")) {
    Write-Host "   Creating Python virtual environment..."
    python -m venv venv 2>&1 | Out-Null
}

# Activate venv
& .\venv\Scripts\Activate.ps1

# Install requirements
Write-Host "   Installing Python packages..."
pip install -q -r requirements.txt 2>&1 | Out-Null

Write-Host "✅ Python environment ready" -ForegroundColor Green
Write-Host ""

# ============================================================================
# Summary & Next Steps
# ============================================================================
Write-Host "╔════════════════════════════════════════════════════════════════╗" -ForegroundColor Green
Write-Host "║                    ✅ SETUP COMPLETE!                         ║" -ForegroundColor Green
Write-Host "╚════════════════════════════════════════════════════════════════╝" -ForegroundColor Green
Write-Host ""

Write-Host "📋 Next Steps:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1️⃣  UPDATE YOUR DOCUMENTATION URLS" -ForegroundColor Cyan
Write-Host "   Edit .env file and update TARGET_URLS with your docs"
Write-Host "   Example:"
Write-Host "   TARGET_URLS=https://docs.yourcompany.com,https://wiki.yourcompany.com"
Write-Host ""

Write-Host "2️⃣  SCRAPE YOUR DOCUMENTATION" -ForegroundColor Cyan
Write-Host "   python src/scraper.py"
Write-Host ""

Write-Host "3️⃣  INDEX THE DOCUMENTS" -ForegroundColor Cyan
Write-Host "   python src/azure_search_indexer.py"
Write-Host ""

Write-Host "4️⃣  TEST THE RAG ASSISTANT" -ForegroundColor Cyan
Write-Host "   python src/assistants_rag.py"
Write-Host ""

Write-Host "📊 Your Resources:" -ForegroundColor Yellow
Write-Host "   Resource Group: $ResourceGroupName" -ForegroundColor Gray
Write-Host "   Search Service: $searchName" -ForegroundColor Gray
Write-Host "   Search Endpoint: $searchEndpoint" -ForegroundColor Gray
Write-Host "   Azure OpenAI: $aoaiEndpoint" -ForegroundColor Gray
Write-Host ""

Write-Host "📝 Configuration saved to: $EnvironmentFile" -ForegroundColor Yellow
Write-Host ""

Write-Host "❓ Need help?" -ForegroundColor Yellow
Write-Host "   See docs/SETUP_GUIDE.md for detailed instructions"
Write-Host ""
