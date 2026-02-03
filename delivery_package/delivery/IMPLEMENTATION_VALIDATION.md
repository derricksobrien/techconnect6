# Post-Lab Implementation Validation Guide

**Purpose**: Verify that labs were executed correctly and resources are properly configured
**Audience**: Technical implementation teams, Cloud Architects, Operations
**Time**: 15-20 minutes per lab validation

---

## 🎯 Validation Framework

### Three-Level Validation

#### Level 1: Resource Deployment ✅
"Did all resources get created?"
- [ ] Resource group exists
- [ ] All Azure services deployed
- [ ] No failed deployments in history

#### Level 2: Service Configuration ✅  
"Are services configured correctly?"
- [ ] Service endpoints are accessible
- [ ] Authentication/credentials work
- [ ] Network connectivity established

#### Level 3: Functional Validation ✅
"Does the solution work end-to-end?"
- [ ] Data flows through pipeline
- [ ] Services communicate successfully
- [ ] Output/results are generated

---

## Lab 1: Containerize Legacy ASP.NET Application

### Level 1: Resource Deployment

```powershell
# Set variables (replace with your values)
$resourceGroup = "rg-mylab"
$location = "eastus"

# Verify resource group exists
az group show --name $resourceGroup

# List all resources in group
az resource list --resource-group $resourceGroup --output table

# Expected resources:
# - Azure Container Registry (ACR)
# - Azure Kubernetes Service (AKS)
# - Azure SQL Database
# - Application Insights
```

**Validation Checklist**:
- [ ] Resource group exists
- [ ] ACR created
- [ ] AKS cluster created
- [ ] SQL Database created
- [ ] Application Insights created
- [ ] No failed deployments

### Level 2: Service Configuration

```powershell
# Check ACR
az acr list --resource-group $resourceGroup
az acr repository list --name <acr-name>

# Check AKS cluster status
az aks show --resource-group $resourceGroup --name <aks-name>
$aksStatus = (az aks show --resource-group $resourceGroup --name <aks-name> | ConvertFrom-Json)
$aksStatus.powerState.code  # Should be "Running"

# Get AKS credentials
az aks get-credentials --resource-group $resourceGroup --name <aks-name>

# Check node status
kubectl get nodes
kubectl get pods --all-namespaces
```

**Validation Checklist**:
- [ ] ACR is accessible
- [ ] AKS cluster status is "Running"
- [ ] kubectl can connect to cluster
- [ ] Nodes are in "Ready" state
- [ ] System pods running

### Level 3: Functional Validation

```powershell
# Deploy sample application to AKS
kubectl create namespace poc
kubectl run nginx --image=nginx --namespace=poc

# Verify deployment
kubectl get pods --namespace=poc

# Expose service
kubectl expose pod nginx --type=LoadBalancer --port=80 --namespace=poc

# Get external IP (wait ~60 seconds for IP assignment)
kubectl get service --namespace=poc
# Note the EXTERNAL-IP

# Test connectivity
# Open browser to http://<EXTERNAL-IP>
# Should see "Welcome to nginx!"

# Cleanup test
kubectl delete namespace poc
```

**Validation Checklist**:
- [ ] Can deploy pods to cluster
- [ ] Services are accessible
- [ ] Load balancer assigns external IP
- [ ] Application responds correctly
- [ ] All resources can be deleted

### Success Indicators
- ✅ All expected resources exist
- ✅ AKS cluster is healthy
- ✅ Sample application deployed and accessible
- ✅ All validation commands returned expected results

---

## Lab 2: Real-Time IoT Analytics Pipeline

### Level 1: Resource Deployment

```powershell
# Set variables
$resourceGroup = "rg-iot-lab"

# Verify all resources
az resource list --resource-group $resourceGroup --output table

# Expected resources:
# - Event Hubs namespace
# - Stream Analytics job
# - Data Lake Storage account
# - Synapse Analytics workspace (optional)
# - Power BI (external)
```

**Validation Checklist**:
- [ ] Resource group exists
- [ ] Event Hubs namespace created
- [ ] Stream Analytics job created
- [ ] Data Lake Storage created
- [ ] All deployments successful

### Level 2: Service Configuration

```powershell
# Check Event Hubs
$ehNamespace = "eh-" + (Get-Random)
az eventhubs namespace show --resource-group $resourceGroup --name $ehNamespace

# List Event Hubs in namespace
az eventhubs eventhub list --resource-group $resourceGroup \
  --namespace-name $ehNamespace --output table

# Check Stream Analytics job
$saJob = "<your-stream-analytics-job-name>"
az stream-analytics job show --resource-group $resourceGroup --job-name $saJob

# Check Data Lake Storage
az storage account list --resource-group $resourceGroup --output table

# Verify storage container exists
az storage container list --account-name <storage-account-name>
```

**Validation Checklist**:
- [ ] Event Hubs namespace is operational
- [ ] Event Hub topics created
- [ ] Stream Analytics job exists
- [ ] Data Lake Storage account accessible
- [ ] Containers/paths created

### Level 3: Functional Validation

```powershell
# Test sending events to Event Hub
$connectionString = az eventhubs namespace authorization-rule keys list \
  --resource-group $resourceGroup \
  --namespace-name <eh-namespace> \
  --name RootManageSharedAccessKey | ConvertFrom-Json | select -ExpandProperty primaryConnectionString

# Sample event (if Event Hub Tools installed)
# Send test data and verify it flows through pipeline

# Check Stream Analytics job output
az stream-analytics output list --resource-group $resourceGroup \
  --job-name <sa-job-name>

# Verify data in Data Lake
az storage blob list --account-name <storage-account> \
  --container-name <output-container> --output table

# Check for recent data files (within last hour)
```

**Validation Checklist**:
- [ ] Can send test events
- [ ] Stream Analytics job is processing
- [ ] Data appears in Data Lake
- [ ] Output format is correct
- [ ] No processing errors

### Success Indicators
- ✅ All required services deployed
- ✅ Event Hubs receiving data
- ✅ Stream Analytics processing events
- ✅ Data flowing to Data Lake
- ✅ Output data is valid

---

## Lab 3: Build RAG-Powered Knowledge Assistant

### Level 1: Resource Deployment

```powershell
# Set variables
$resourceGroup = "rg-ai-lab"

# List all resources
az resource list --resource-group $resourceGroup --output table

# Expected resources:
# - Azure OpenAI Service
# - Azure AI Search service
# - App Service / Azure Container Instances
# - Cosmos DB (optional)
# - Key Vault
```

**Validation Checklist**:
- [ ] Resource group exists
- [ ] Azure OpenAI deployed
- [ ] AI Search service deployed
- [ ] App Service/Container deployed
- [ ] Key Vault created

### Level 2: Service Configuration

```powershell
# Check Azure OpenAI
az cognitiveservices account list --resource-group $resourceGroup \
  --output table

# Get OpenAI endpoint
$openaiAccount = az cognitiveservices account show \
  --resource-group $resourceGroup --name <openai-account-name>
$openaiEndpoint = $openaiAccount | ConvertFrom-Json | select -ExpandProperty properties.endpoint

# Check AI Search service
az search service show --resource-group $resourceGroup --name <search-service-name>

# Verify search index exists
az search index list --resource-group $resourceGroup --service-name <search-service-name>

# Check App Service status
az appservice plan show --resource-group $resourceGroup --name <app-plan-name>
```

**Validation Checklist**:
- [ ] OpenAI resource is accessible
- [ ] API key is configured
- [ ] AI Search service is running
- [ ] Search index is created
- [ ] App Service is operational

### Level 3: Functional Validation

```powershell
# Test OpenAI API (requires API key in environment)
$apiKey = (Get-Item env:OPENAI_API_KEY).Value
$endpoint = "https://<your-openai-resource>.openai.azure.com/openai/deployments/<model-name>/chat/completions?api-version=2024-02-15-preview"

# Make test request
$payload = @{
    messages = @(@{
        role = "user"
        content = "Hello, who are you?"
    })
    max_tokens = 100
} | ConvertTo-Json

$headers = @{
    "api-key" = $apiKey
    "Content-Type" = "application/json"
}

$response = Invoke-WebRequest -Uri $endpoint -Method Post -Headers $headers -Body $payload
$response.Content | ConvertFrom-Json | select -ExpandProperty choices

# Test AI Search index (search for sample data)
$searchEndpoint = "https://<search-service>.search.windows.net/indexes/<index-name>/docs?api-version=2023-11-01&search=*"
$searchResponse = Invoke-WebRequest -Uri $searchEndpoint -Method Get \
  -Headers @{"api-key" = "<search-api-key>"}
$searchResponse.Content | ConvertFrom-Json | select -ExpandProperty value | measure

# Test App Service endpoint
$appUrl = "https://<app-service-name>.azurewebsites.net/health"
$health = Invoke-WebRequest -Uri $appUrl
$health.StatusCode  # Should be 200
```

**Validation Checklist**:
- [ ] OpenAI API responding correctly
- [ ] Chat completion works
- [ ] AI Search returns results
- [ ] App Service is accessible
- [ ] Health endpoints returning 200

### Success Indicators
- ✅ All AI services deployed
- ✅ OpenAI model accessible
- ✅ Search index populated
- ✅ App Service responding
- ✅ End-to-end queries working

---

## 🔍 General Validation Commands

### Resource Validation
```powershell
# Count resources by type
az resource list --resource-group $resourceGroup \
  --query "length([])" --output tsv

# Check for failed deployments
az deployment group list --resource-group $resourceGroup \
  --query "[?properties.provisioningState=='Failed']"

# Get all recent operations
az provider operation list --query "[].name" --output table
```

### Cost Validation
```powershell
# Estimate daily cost
# Note: This requires Azure Cost Management API
az costmanagement query --timeframe TheLastMonth \
  --type "Usage" --dataset properties.usageDetails[0] \
  --aggregation "totalCost={\"name\":\"PreTaxCost\",\"function\":\"Sum\"}"

# Or use Azure Portal:
# Portal > Cost Management > Cost Analysis
# Filter by resource group and date range
```

### Performance Validation
```powershell
# Check resource metrics
az monitor metrics list --resource /subscriptions/<sub-id>/resourceGroups/$resourceGroup/providers/Microsoft.Compute/virtualMachines/<vm-name>

# For Application Insights
az monitor app-insights component show --resource-group $resourceGroup --app <insights-name>
```

---

## ⚠️ Troubleshooting Validation Failures

### Resource Doesn't Exist
```powershell
# Check if resource was actually created
az resource list --resource-group $resourceGroup --query "[].name"

# Check deployment history for errors
az deployment group list --resource-group $resourceGroup --query "[].{name:name,state:properties.provisioningState}"

# Action: Review lab steps, re-run failed deployment or recreate resource
```

### Service Not Responding
```powershell
# Check service health
az monitor service-health-status list

# Check network connectivity
Test-NetConnection <service-endpoint> -Port 443

# Check firewall rules
az network nsg rule list --resource-group $resourceGroup --nsg-name <nsg-name>

# Action: Verify network rules, check service status, restart service if needed
```

### Performance Issues
```powershell
# Check resource capacity/utilization
az monitor metrics list --resource <resource-id> --interval PT1M --start-time (Get-Date).AddHours(-1)

# For AKS: Check node resources
kubectl top nodes
kubectl top pods --all-namespaces

# Action: Scale up resources, optimize queries, increase quotas
```

---

## 📊 Validation Report Template

Use this template to document validation results:

```
=== POC LAB VALIDATION REPORT ===

Date Validated: _________________
Lab Name: _________________
Resource Group: _________________
Validated By: _________________

LEVEL 1 - RESOURCE DEPLOYMENT
- Resource Group: [ ] Pass [ ] Fail
- All Services Deployed: [ ] Pass [ ] Fail
- No Failed Deployments: [ ] Pass [ ] Fail

LEVEL 2 - SERVICE CONFIGURATION
- Services Accessible: [ ] Pass [ ] Fail
- Authentication Works: [ ] Pass [ ] Fail
- Network Connectivity OK: [ ] Pass [ ] Fail

LEVEL 3 - FUNCTIONAL VALIDATION
- End-to-End Works: [ ] Pass [ ] Fail
- Data Flow Correct: [ ] Pass [ ] Fail
- Output Verified: [ ] Pass [ ] Fail

OVERALL RESULT: [ ] PASS [ ] FAIL

Issues Found:
- _______________
- _______________

Resolution:
- _______________
- _______________

Approved for: [ ] Development [ ] Testing [ ] Production
```

---

## ✅ Sign-Off Checklist

- [ ] All 3 validation levels completed
- [ ] All resources verified
- [ ] Services functioning correctly
- [ ] Documentation updated
- [ ] Cleanup plan documented
- [ ] Team trained on deployment
- [ ] Handed off to operations

---

**Next Step**: If validation passes, labs are ready for team training or production deployment! 🎉
