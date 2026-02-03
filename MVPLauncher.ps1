#!/usr/bin/env pwsh
<#
.SYNOPSIS
    POC-to-Lab MVP Launcher
    
.DESCRIPTION
    Orchestrates the complete pipeline: Knowledge Discovery → POC Generation → Lab Conversion → Validation → Delivery Package
    
.PARAMETER SolutionAreas
    Solution areas to process (options: cloud_infrastructure, data_analytics, ai_ml)
    
.PARAMETER OutputDir
    Directory for generated output
    
.PARAMETER SkipDiscovery
    Skip the knowledge discovery step
    
.PARAMETER DryRunValidation
    Dry-run lab validation without executing Azure CLI commands
    
.PARAMETER FullValidation
    Execute actual Azure CLI commands for lab validation
    
.EXAMPLE
    .\MVPLauncher.ps1 -SolutionAreas ai_ml, data_analytics
    
.EXAMPLE
    .\MVPLauncher.ps1 -FullValidation -OutputDir './delivery'
#>

param(
    [Parameter(Mandatory = $false)]
    [string[]]$SolutionAreas = @("cloud_infrastructure", "data_analytics", "ai_ml"),
    
    [Parameter(Mandatory = $false)]
    [string]$OutputDir = "./delivery_package",
    
    [Parameter(Mandatory = $false)]
    [switch]$SkipDiscovery,
    
    [Parameter(Mandatory = $false)]
    [switch]$DryRunValidation = $true,
    
    [Parameter(Mandatory = $false)]
    [switch]$FullValidation
)

# Configuration
$script:ErrorActionPreference = "Stop"
$script:InformationPreference = "Continue"

# Colors for output
$colors = @{
    Success = "Green"
    Error   = "Red"
    Warning = "Yellow"
    Info    = "Cyan"
}

function Write-Status {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Message,
        
        [Parameter(Mandatory = $false)]
        [ValidateSet("Success", "Error", "Warning", "Info")]
        [string]$Level = "Info"
    )
    
    $color = $colors[$Level]
    Write-Host "[$Level] $Message" -ForegroundColor $color
}

function Test-Prerequisites {
    Write-Status "Checking prerequisites..." -Level Info
    
    # Check Python
    try {
        $pythonVersion = python --version 2>&1
        Write-Status "✓ Python: $pythonVersion" -Level Success
    }
    catch {
        Write-Status "✗ Python not found. Install from https://www.python.org/downloads/" -Level Error
        exit 1
    }
    
    # Check pip
    try {
        $pipVersion = pip --version 2>&1
        Write-Status "✓ Pip: $pipVersion" -Level Success
    }
    catch {
        Write-Status "✗ Pip not found" -Level Error
        exit 1
    }
    
    # Check Azure CLI (for validation)
    try {
        $azVersion = az --version 2>&1 | Select-Object -First 1
        Write-Status "✓ Azure CLI: $azVersion" -Level Success
    }
    catch {
        Write-Status "⚠ Azure CLI not found (required for validation)" -Level Warning
    }
    
    # Check if requirements are installed
    Write-Status "Checking Python dependencies..." -Level Info
    python -c "import aiohttp, beautifulsoup4" 2>&1
    if ($LASTEXITCODE -ne 0) {
        Write-Status "Installing dependencies..." -Level Info
        pip install -r requirements.txt
    }
    else {
        Write-Status "✓ Dependencies already installed" -Level Success
    }
}

function Start-Pipeline {
    param(
        [string[]]$Areas,
        [string]$OutputDirectory,
        [bool]$DryRun
    )
    
    Write-Host "`n" + ("█" * 70) -ForegroundColor Cyan
    Write-Host "█ POC-TO-LAB MVP - LAUNCHING PIPELINE" -ForegroundColor Cyan
    Write-Host ("█" * 70) -ForegroundColor Cyan
    Write-Host ""
    
    # Prepare arguments
    $args = @(
        "-m", "src.cli",
        "--solution-areas", $Areas,
        "--output-dir", $OutputDirectory
    )
    
    if ($DryRun) {
        $args += "--dry-run-validation"
    }
    else {
        $args += "--full-validation"
    }
    
    # Run pipeline
    Write-Status "Starting pipeline execution..." -Level Info
    Write-Host ""
    
    python @args
    
    if ($LASTEXITCODE -eq 0) {
        Write-Status "Pipeline completed successfully!" -Level Success
        
        Write-Host ""
        Write-Host "📦 Delivery Package Location:" -ForegroundColor Green
        Write-Host "   $OutputDirectory" -ForegroundColor Green
        Write-Host ""
        Write-Host "📖 Next Steps:" -ForegroundColor Green
        Write-Host "   1. Review: $OutputDirectory/delivery/README.md" -ForegroundColor Green
        Write-Host "   2. Guide: $OutputDirectory/delivery/CUSTOMER_GUIDE.md" -ForegroundColor Green
        Write-Host "   3. Labs: Open a lab from $OutputDirectory/labs/" -ForegroundColor Green
        Write-Host ""
    }
    else {
        Write-Status "Pipeline failed with exit code $LASTEXITCODE" -Level Error
        exit $LASTEXITCODE
    }
}

function Show-Summary {
    param(
        [string[]]$Areas,
        [string]$OutputDirectory,
        [bool]$SkipKnowledgeDiscovery,
        [bool]$DryRun
    )
    
    Write-Host ""
    Write-Host "═" * 70 -ForegroundColor Cyan
    Write-Host "PIPELINE CONFIGURATION" -ForegroundColor Cyan
    Write-Host "═" * 70 -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Solution Areas:    $($Areas -join ', ')" -ForegroundColor Yellow
    Write-Host "Output Directory:  $OutputDirectory" -ForegroundColor Yellow
    Write-Host "Skip Discovery:    $SkipKnowledgeDiscovery" -ForegroundColor Yellow
    Write-Host "Validation Mode:   $(if($DryRun) { 'Dry-Run (Safe)' } else { 'Full Execution' })" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "PIPELINE STEPS:" -ForegroundColor Cyan
    Write-Host "  1. ☐ Knowledge Discovery (GitHub + Microsoft Docs)" -ForegroundColor White
    Write-Host "  2. ☐ POC Generation (Markdown documents)" -ForegroundColor White
    Write-Host "  3. ☐ Lab Conversion (Executable steps)" -ForegroundColor White
    Write-Host "  4. ☐ Lab Validation (Azure CLI testing)" -ForegroundColor White
    Write-Host "  5. ☐ Delivery Package Creation (Customer-ready)" -ForegroundColor White
    Write-Host ""
}

# Main
function Main {
    Clear-Host
    
    Write-Host "╔" + ("═" * 68) + "╗" -ForegroundColor Cyan
    Write-Host "║ POC-TO-LAB MVP: Transform POCs into Executable Azure Labs ║" -ForegroundColor Cyan
    Write-Host "║ Status: READY FOR CLOUD SOLUTION ARCHITECT DELIVERY       ║" -ForegroundColor Green
    Write-Host "╚" + ("═" * 68) + "╝" -ForegroundColor Cyan
    Write-Host ""
    
    # Test prerequisites
    Test-Prerequisites
    
    # Show summary
    Show-Summary -Areas $SolutionAreas -OutputDirectory $OutputDir -SkipKnowledgeDiscovery $SkipDiscovery -DryRun $DryRunValidation
    
    # Confirm execution
    Write-Host "Press Enter to start pipeline, or Ctrl+C to cancel..." -ForegroundColor Yellow
    Read-Host | Out-Null
    
    # Run pipeline
    Start-Pipeline -Areas $SolutionAreas -OutputDirectory $OutputDir -DryRun $DryRunValidation
    
    Write-Host ""
    Write-Host "╔" + ("═" * 68) + "╗" -ForegroundColor Green
    Write-Host "║ MVP PIPELINE COMPLETE - READY FOR DELIVERY! 🎉                  ║" -ForegroundColor Green
    Write-Host "╚" + ("═" * 68) + "╝" -ForegroundColor Green
    Write-Host ""
}

# Execute main
Main
