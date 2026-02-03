# POC-to-Lab MVP: Quick Start Guide

## 🚀 Launch in 5 Minutes

### Option 1: PowerShell (Recommended - Windows)

```powershell
# 1. Open PowerShell as Administrator
# 2. Navigate to project directory
cd C:\Users\derri\Code\techconnect6

# 3. Run the MVP launcher
.\MVPLauncher.ps1

# 4. Follow the prompts
# The script will:
#    - Check prerequisites
#    - Display configuration
#    - Run the complete pipeline
#    - Generate delivery package
```

### Option 2: Python CLI (All Platforms)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the CLI
python -m src.cli --solution-areas ai_ml data_analytics cloud_infrastructure

# 3. Monitor progress
# The script will generate delivery_package/ with all outputs
```

### Option 3: Individual Steps (Custom)

```python
# Generate just POCs
from src.poc_generator import create_sample_pocs
pocs = create_sample_pocs()

# Convert to labs
from src.lab_converter import LabConverter
converter = LabConverter()
lab = converter._create_aks_lab_template()
converter.save_lab(lab, "labs/")

# Validate labs
from src.lab_validator import LabValidator
validator = LabValidator(dry_run=True)
result = validator.execute_command("az group list")
```

---

## 📁 What Gets Generated

After running the MVP, you'll have:

```
delivery_package/
├── knowledge_base.json           # Indexed GitHub repos & docs
├── pocs/                         # Proof of Concept documents
│   ├── containerize_legacy_aspnet_application.md
│   ├── real_time_iot_analytics_pipeline.md
│   └── build_rag_powered_knowledge_assistant.md
├── labs/                         # Executable labs
│   ├── deploy_container_application_to_aks_lab.md
│   ├── build_real_time_analytics_with_synapse_lab.md
│   └── build_rag_solution_lab.md
├── validation_reports/           # Azure CLI validation results
│   ├── aks_lab_validation.txt
│   ├── synapse_lab_validation.txt
│   └── rag_lab_validation.txt
└── delivery/                     # Customer-ready package
    ├── README.md                 # Overview & links
    ├── CUSTOMER_GUIDE.md         # How to execute labs
    ├── SETUP_CHECKLIST.md        # Prerequisites
    └── metadata.json             # Package information
```

---

## 📖 Understanding the Output

### POC Documents

Each POC includes:
- ✅ Executive summary
- ✅ Architecture diagram
- ✅ Azure services overview
- ✅ Prerequisites and costs
- ✅ Deployment instructions
- ✅ Step-by-step guide
- ✅ Troubleshooting

**Use**: Show customers what solution looks like and confirm approach before lab execution.

### Lab Documents

Each lab includes:
- ✅ Learning objectives
- ✅ Prerequisites checklist
- ✅ Step-by-step Azure CLI commands
- ✅ Validation commands for each step
- ✅ Expected output descriptions
- ✅ Cleanup procedures
- ✅ Cost estimates

**Use**: Execute hands-on, step-by-step on customer's Azure subscription.

### Validation Reports

Reports confirm:
- ✅ All Azure CLI commands are syntactically correct
- ✅ Resources are created successfully
- ✅ Services are configured properly
- ✅ Connectivity is validated
- ✅ Lab is ready for CSA delivery

**Use**: Assure customers lab has been tested and will work.

---

## 🎯 Typical Workflow

### For Cloud Solution Architects (CSAs)

1. **Run MVP Launcher**
   ```powershell
   .\MVPLauncher.ps1
   ```

2. **Review Generated Outputs**
   - Check `delivery_package/delivery/README.md` for overview
   - Review POC documents for architecture validation
   - Examine lab validation reports

3. **Customize for Customer**
   - Edit POCs to match customer scenario
   - Adjust Azure services for specific requirements
   - Update cost estimates based on workload

4. **Deliver to Customer**
   - Share delivery package via GitHub or secure storage
   - Include CUSTOMER_GUIDE.md for implementation instructions
   - Provide SETUP_CHECKLIST.md for prerequisites
   - Review validation reports to demonstrate readiness

5. **Support Lab Execution**
   - Help customer prepare environment
   - Guide through lab steps
   - Troubleshoot issues using validation reports

### For Customers

1. **Complete Setup Checklist**
   - Install Azure CLI
   - Authenticate with Azure
   - Verify resource quotas
   - Prepare environment

2. **Review CUSTOMER_GUIDE.md**
   - Understand objectives
   - Check prerequisites
   - Estimate time and costs

3. **Execute Lab**
   - Open lab markdown document
   - Copy each Azure CLI command
   - Paste into PowerShell/Bash terminal
   - Validate each step succeeds
   - Move to next step

4. **Review Results**
   - Check deployed resources in Azure Portal
   - Understand architecture implemented
   - Collect cost information
   - Document for production planning

5. **Cleanup**
   - Run cleanup commands from lab
   - Verify resources deleted
   - Confirm costs stop accruing

---

## 🔧 Configuration & Customization

### Adjust Solution Areas

```powershell
# Run for specific solutions only
.\MVPLauncher.ps1 -SolutionAreas ai_ml

# Run for multiple solutions
.\MVPLauncher.ps1 -SolutionAreas cloud_infrastructure, data_analytics
```

### Change Output Location

```powershell
.\MVPLauncher.ps1 -OutputDir "C:\delivery\customer-poc"
```

### Run Full Validation (Real Azure Resources)

```powershell
# WARNING: Creates actual Azure resources!
.\MVPLauncher.ps1 -FullValidation

# This requires:
# - Azure subscription
# - Sufficient resource quota
# - 30-60 minutes execution time
# - $20-50 resource costs (remember to cleanup!)
```

### Skip Knowledge Discovery

```powershell
# Fast generation using templates only
.\MVPLauncher.ps1 -SkipDiscovery
```

---

## 🧪 Validation & Testing

### Dry-Run Validation (Default - Safe)

```
Pipeline Flow:
1. Parse Azure CLI commands from labs
2. Check command syntax
3. Verify service dependencies
4. Generate validation report

⏱️  Time: ~2-3 minutes
💰 Cost: Free
⚠️  Risk: None
```

### Full Validation (Advanced)

```
Pipeline Flow:
1. Create actual Azure resources
2. Execute Azure CLI commands
3. Test resource connectivity
4. Verify configurations
5. Cleanup resources

⏱️  Time: 30-60 minutes
💰 Cost: $20-50
⚠️  Risk: Uses real subscription
```

---

## 📊 Solution Area Quick Reference

### 1. Cloud Infrastructure & Modernization

**Best for**: Companies modernizing legacy applications

**What You'll Learn**:
- Containerize legacy applications
- Deploy to Azure Kubernetes Service (AKS)
- Configure networking and security
- Implement monitoring

**Estimated Time**: 2-3 hours

**Cost**: ~$150/month for POC

**Example Scenario**:
```
Old Approach                    New Approach
┌──────────────────┐           ┌──────────────┐
│ On-Prem ASP.NET  │           │ Container    │
│ (VM-based)       │    ====>  │ (Docker)     │
│ Large, expensive │           │ Lighter      │
└──────────────────┘           │ Scalable     │
                               └──────────────┘
                                      ↓
                               ┌──────────────┐
                               │ AKS Cluster  │
                               │ Managed      │
                               │ Scalable     │
                               └──────────────┘
```

---

### 2. Data & Analytics

**Best for**: Companies building data pipelines and insights

**What You'll Learn**:
- Ingest real-time event data
- Process streaming data
- Query with Synapse Analytics
- Visualize with Power BI

**Estimated Time**: 2-2.5 hours

**Cost**: ~$300/month for POC

**Example Scenario**:
```
IoT Devices
     ↓
Event Hubs (ingest)
     ↓
Stream Analytics (process)
     ↓
Data Lake (store)
     ↓
Synapse Analytics (query)
     ↓
Power BI (visualize)
```

---

### 3. AI & Machine Learning

**Best for**: Companies building intelligent applications

**What You'll Learn**:
- Implement RAG (Retrieval-Augmented Generation)
- Use Azure OpenAI with grounding
- Create semantic search
- Build intelligent assistants

**Estimated Time**: 1.5-2 hours

**Cost**: ~$100/month for POC

**Example Scenario**:
```
Your Documentation
       ↓
AI Search Index
       ↓
Azure OpenAI
       ↓
RAG-Powered Assistant
       ↓
Customer-Facing App
```

---

## ❓ Troubleshooting

### "Python not found"
```powershell
# Install Python 3.10+
# Download: https://www.python.org/downloads/
# Then verify:
python --version
```

### "pip install fails"
```powershell
# Upgrade pip
python -m pip install --upgrade pip

# Try install again
pip install -r requirements.txt
```

### "Azure CLI not found"
```powershell
# Required for validation
# Download: https://aka.ms/azurecli

# Verify after install:
az --version
```

### "Permission denied" (Linux/Mac)
```bash
# Make script executable
chmod +x MVPLauncher.ps1

# Run with pwsh if available
pwsh ./MVPLauncher.ps1
```

### "Not authenticated with Azure"
```powershell
# Login to Azure
az login

# Verify authentication
az account show

# Select subscription if multiple exist
az account set --subscription <subscription-id>
```

---

## 📚 Next Steps

### After Running MVP

1. **Review Delivery Package**
   - Open `delivery_package/delivery/README.md`
   - Read `CUSTOMER_GUIDE.md`
   - Check `SETUP_CHECKLIST.md`

2. **Execute a Lab**
   - Choose a lab from `delivery_package/labs/`
   - Follow the step-by-step instructions
   - Validate each step completes

3. **Customize for Your Customer**
   - Edit POC documents with customer-specific information
   - Adjust Azure services based on requirements
   - Update cost estimates for their workload

4. **Share & Support**
   - Host on GitHub repository
   - Provide to customer for hands-on learning
   - Support during execution

5. **Plan Production Deployment**
   - Design for high availability
   - Implement security controls
   - Establish monitoring and alerting
   - Plan disaster recovery

---

## 🎓 Learning Path

### Beginner
Start with **CUSTOMER_GUIDE.md**
→ **SETUP_CHECKLIST.md**
→ Pick **Any Lab**

### Intermediate
Review all **POC Documents**
→ Pick **All Labs**
→ Execute in sequence

### Advanced
Customize **Lab Templates**
→ Add new **Azure Services**
→ Create **New Solution Areas**

---

## 📞 Support Resources

### Microsoft Learning
- [Azure Fundamentals](https://learn.microsoft.com/en-us/azure/fundamentals/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)

### Azure Services
- [AKS Documentation](https://learn.microsoft.com/en-us/azure/aks/)
- [Synapse Analytics](https://learn.microsoft.com/en-us/azure/synapse-analytics/)
- [Azure OpenAI Service](https://learn.microsoft.com/en-us/azure/ai-services/openai/)

### Tools & CLIs
- [Azure CLI Reference](https://learn.microsoft.com/cli/azure/)
- [kubectl Documentation](https://kubernetes.io/docs/)

---

## 🎉 Ready to Launch!

**Everything is configured and ready to go.**

```powershell
# Windows PowerShell - Run this now:
.\MVPLauncher.ps1

# Or Python:
python -m src.cli --help

# The delivery package will be generated in:
# ./delivery_package/
```

**Questions?** Check MVP_ARCHITECTURE.md for detailed documentation.

**Enjoy! 🚀**
