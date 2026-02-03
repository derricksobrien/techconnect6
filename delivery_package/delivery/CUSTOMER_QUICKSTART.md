# POC-to-Lab MVP: Customer Quick Start (5 Minutes)

**Generated**: 2026-02-03
**Format**: Simple, actionable steps for immediate use

---

## ⚡ Quick Start (5 Minutes)

### Step 1: Understand What You Have
```
This delivery package contains 3 complete solutions:

✅ Containerize Legacy ASP.NET Application (Cloud Infrastructure)
✅ Real-Time IoT Analytics Pipeline (Data & Analytics)  
✅ Build RAG-Powered Knowledge Assistant (AI & Machine Learning)

Each solution includes:
  • POC document (understand the approach)
  • Lab document (hands-on implementation)
  • Validation reports (confirm it works)
```

### Step 2: Check Prerequisites (2 minutes)
```powershell
# Verify Azure CLI installed
az --version

# Login to Azure
az login

# Verify subscription access
az account show
```

**Not ready?** → Follow [SETUP_CHECKLIST.md](SETUP_CHECKLIST.md)

### Step 3: Pick a Lab
1. Review the **POC document** (5-10 min read)
2. Open the **Lab document** (implementation guide)
3. Execute the **Azure CLI commands** step by step
4. Run **cleanup** when done

**Estimated time**: 2-3 hours per lab (includes setup, execution, cleanup)

---

## 📋 Available Labs

### Lab 1: Containerize Legacy ASP.NET Application
- **Skill Level**: Intermediate
- **Time**: 120 minutes
- **Cost**: $150-500/month
- **Services**: AKS, ACR, SQL Database, Application Insights
- **Best For**: Modernizing legacy applications
- **Files**: 
  - POC: `../pocs/containerize_legacy_asp.net_application.md`
  - Lab: `../labs/containerize_legacy_asp.net_application_lab.md`

### Lab 2: Real-Time IoT Analytics Pipeline  
- **Skill Level**: Intermediate
- **Time**: 120 minutes
- **Cost**: $150-500/month
- **Services**: Event Hubs, Stream Analytics, Data Lake, Synapse, Power BI
- **Best For**: Real-time analytics from IoT devices
- **Files**:
  - POC: `../pocs/real-time_iot_analytics_pipeline.md`
  - Lab: `../labs/real-time_iot_analytics_pipeline_lab.md`

### Lab 3: Build RAG-Powered Knowledge Assistant
- **Skill Level**: Intermediate
- **Time**: 120 minutes
- **Cost**: $150-500/month
- **Services**: Azure OpenAI, AI Search, App Service, Cosmos DB, Key Vault
- **Best For**: Building intelligent assistants with proprietary knowledge
- **Files**:
  - POC: `../pocs/build_rag-powered_knowledge_assistant.md`
  - Lab: `../labs/build_rag-powered_knowledge_assistant_lab.md`

---

## 🚀 Running Your First Lab

### Before You Start
```powershell
# Open PowerShell as Administrator
# Set your subscription (replace with your subscription ID)
az account set --subscription "YOUR-SUBSCRIPTION-ID"

# Create a variable for your resource group name
$resourceGroup = "rg-poc-$(Get-Random)"
$location = "eastus"
```

### During Lab
1. **Copy each command** from the lab document
2. **Paste into PowerShell**
3. **Wait for completion** (watch for ✅ success messages)
4. **Validate** using validation commands in the lab
5. **Proceed** to next step when successful

### After Lab
```powershell
# Delete resource group to stop incurring costs
az group delete --name $resourceGroup --yes --no-wait

# Verify deletion
az group list | select id,name | findstr $resourceGroup
```

---

## 💡 Tips for Success

### Cost Management
- ✅ **Always cleanup resources** after testing
- ✅ **Use appropriate SKU sizes** (smaller = cheaper for POC)
- ✅ **Monitor costs** in Azure Portal during lab
- ✅ **Set alerts** for unexpected charges

### Common Issues & Quick Fixes

**"Azure CLI not found"**
- Download: https://aka.ms/azurecli
- Verify: `az --version`

**"Authentication failed"**
- Run: `az login`
- Check: `az account show`

**"Resource creation failed"**
- Check quota: `az vm list-usage --location eastus`
- Try different region: `$location = "westus"`
- Check Azure Portal for detailed error

**"Command timeout"**
- Some commands take 10-15 minutes
- Check Azure Portal: Resource → Deployments
- If stuck >30 min, cancel and retry

---

## 📞 Get Help

### In the Lab Documents
- **Troubleshooting section** → Common issues specific to lab
- **Validation commands** → Verify each step worked
- **Support links** → Microsoft documentation

### In This Package
- **README.md** → Package overview and navigation
- **CUSTOMER_GUIDE.md** → Detailed implementation guide
- **SETUP_CHECKLIST.md** → Environment validation

### External Resources
- **Azure Docs**: https://learn.microsoft.com
- **Azure CLI Help**: `az [command] --help`
- **Azure Architecture**: https://learn.microsoft.com/en-us/azure/architecture/
- **Stack Overflow**: Tag `azure`

---

## ✅ Success Criteria

You've successfully completed a lab when:
- ✅ All Azure CLI commands executed without errors
- ✅ Validation commands return expected results
- ✅ You can list created resources: `az resource list -g $resourceGroup`
- ✅ You understand what was deployed and why
- ✅ All resources are successfully deleted

---

## 🎯 Next Steps After Lab

### Option 1: Try Another Lab
- Choose a different solution area
- Follow same process as first lab
- Each lab is independent

### Option 2: Expand to Production
1. **Security** - Add authentication, encryption, RBAC
2. **Monitoring** - Enable Application Insights, Log Analytics
3. **Scaling** - Add high availability and disaster recovery
4. **Operations** - Document runbooks and procedures
5. **Cost** - Optimize SKUs and auto-shutdown policies

### Option 3: Customize
- Modify parameters (sizes, counts, regions)
- Integrate with existing services
- Add additional security controls
- Implement organizational naming standards

---

## 📊 What You'll Learn

### Cloud Infrastructure Lab
- How to containerize legacy applications
- Kubernetes deployment and management
- Container registry and image management
- Monitoring containerized workloads

### Data Analytics Lab
- Real-time data ingestion with Event Hubs
- Stream processing with Stream Analytics
- Data lake storage and organization
- Analytics and visualization with Power BI

### AI/ML Lab
- Retrieval-Augmented Generation (RAG) pattern
- Azure OpenAI service integration
- Semantic search with AI Search
- Vector database management

---

**Ready to get started? Pick a lab and begin!** 🚀

For detailed instructions, see [CUSTOMER_GUIDE.md](CUSTOMER_GUIDE.md)
