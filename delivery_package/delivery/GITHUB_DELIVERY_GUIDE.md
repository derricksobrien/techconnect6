# GitHub Delivery & Access Guide

**For**: Cloud Solution Architects & Customer Technical Leads
**Purpose**: Download and use POC-to-Lab MVP package from GitHub

---

## 📥 Getting the Delivery Package

### Option 1: Download ZIP (Easiest)
```powershell
# 1. Go to GitHub Repository
#    https://github.com/derricksobrien/techconnect6

# 2. Click "Code" button → Download ZIP

# 3. Extract ZIP to your working directory
Expand-Archive -Path "techconnect6-MVP.zip" -DestinationPath "C:\Projects\"

# 4. Navigate to delivery package
cd "C:\Projects\techconnect6-MVP\delivery_package\delivery"

# 5. Start with README.md or CUSTOMER_QUICKSTART.md
notepad README.md
```

### Option 2: Clone Repository (For Git Users)
```bash
# Clone the repository
git clone https://github.com/derricksobrien/techconnect6.git

# Navigate to MVP branch
cd techconnect6
git checkout MVP

# Access delivery package
cd delivery_package/delivery
cat README.md
```

### Option 3: Direct File Access (Browser)
```
Navigate to: https://github.com/derricksobrien/techconnect6

Structure:
├── MVP (branch)
│   ├── delivery_package/
│   │   ├── delivery/          ← Start here
│   │   │   ├── README.md
│   │   │   ├── CUSTOMER_QUICKSTART.md
│   │   │   ├── CUSTOMER_GUIDE.md
│   │   │   └── SETUP_CHECKLIST.md
│   │   ├── pocs/              ← Reference materials
│   │   │   ├── containerize_legacy_asp.net_application.md
│   │   │   ├── real-time_iot_analytics_pipeline.md
│   │   │   └── build_rag-powered_knowledge_assistant.md
│   │   └── labs/              ← Implementation guides
│   │       ├── containerize_legacy_asp.net_application_lab.md
│   │       ├── real-time_iot_analytics_pipeline_lab.md
│   │       └── build_rag-powered_knowledge_assistant_lab.md
```

---

## 🔐 Access Requirements

### For GitHub Access
- ✅ GitHub account (free tier sufficient)
- ✅ Internet access to github.com
- ✅ No special permissions required (public repository)

### For Running Labs
- ✅ Azure subscription (paid or trial)
- ✅ Contributor role in Azure subscription
- ✅ Azure CLI 2.50+ installed locally
- ✅ PowerShell 5.1+ or Bash shell

---

## 📋 File Organization

### 🎯 For Customers: Start Here
```
delivery_package/delivery/
├── README.md                  ← Overview of package
├── CUSTOMER_QUICKSTART.md     ← 5-minute quick start
├── CUSTOMER_GUIDE.md          ← Detailed implementation guide
├── SETUP_CHECKLIST.md         ← Pre-lab validation
└── metadata.json              ← Machine-readable manifest
```

**Recommended Reading Order**:
1. `README.md` (2 min) - Understand what you have
2. `CUSTOMER_QUICKSTART.md` (5 min) - See how to use it
3. `SETUP_CHECKLIST.md` (10 min) - Prepare your environment
4. `CUSTOMER_GUIDE.md` (review as needed) - Deep dive on any lab

### 📚 Reference Materials: POCs
```
delivery_package/pocs/
├── containerize_legacy_asp.net_application.md
├── real-time_iot_analytics_pipeline.md
└── build_rag-powered_knowledge_assistant.md
```

Each POC includes:
- Executive summary
- Architecture overview
- Services required
- Cost estimates
- Prerequisites
- Deployment approach

### 🧪 Lab Implementations: Executable Labs
```
delivery_package/labs/
├── containerize_legacy_asp.net_application_lab.md
├── real-time_iot_analytics_pipeline_lab.md
└── build_rag-powered_knowledge_assistant_lab.md
```

Each Lab includes:
- Step-by-step instructions
- Copy-paste ready Azure CLI commands
- Validation commands for each step
- Troubleshooting guides
- Automatic cleanup scripts

---

## 🚀 Recommended Implementation Workflow

### Week 1: Assessment & Planning
```
Day 1-2:
  ✓ Read README.md
  ✓ Review CUSTOMER_QUICKSTART.md
  ✓ Choose which lab matches your use case

Day 3-5:
  ✓ Run SETUP_CHECKLIST.md
  ✓ Validate Azure CLI and subscription access
  ✓ Read chosen POC document (understand architecture)
```

### Week 2: First Lab Execution
```
Day 6-7:
  ✓ Execute lab in non-production environment
  ✓ Spend 2-3 hours for complete lab (setup + execution + cleanup)
  ✓ Validate all steps complete successfully
  ✓ Document any customizations

Day 8:
  ✓ Review deployed resources
  ✓ Clean up resources
  ✓ Document learnings
```

### Week 3: Additional Labs & Planning
```
Day 9-14:
  ✓ Execute additional labs (if needed)
  ✓ Compare solutions to your requirements
  ✓ Plan production implementation approach
  ✓ Identify customizations needed
```

### Beyond: Production Deployment
```
✓ Apply enterprise security policies
✓ Configure high availability
✓ Enable monitoring and alerting
✓ Document operational procedures
✓ Train support team
✓ Plan go-live process
```

---

## 📤 Sharing with Stakeholders

### For Executives
**Share**: `delivery_package/delivery/README.md`
- Overview of solutions
- What they can do
- Business value

### For Architects
**Share**: `delivery_package/pocs/`
- Architecture details
- Service selections
- Design patterns

### For Implementation Teams
**Share**: `delivery_package/labs/` + `delivery_package/delivery/SETUP_CHECKLIST.md`
- Step-by-step labs
- Validation procedures
- Troubleshooting guides

### For Operations
**Share**: `delivery_package/labs/` (Cleanup section) + `delivery_package/delivery/SETUP_CHECKLIST.md`
- How to create resources
- How to delete resources
- Cost monitoring tips

---

## 🔄 Git Workflow for Customization

### If You Want to Customize Labs
```bash
# 1. Fork the repository (optional, for tracking your changes)
#    GitHub UI: Click "Fork"

# 2. Clone your fork
git clone https://github.com/YOUR-ACCOUNT/techconnect6.git

# 3. Check out MVP branch
cd techconnect6
git checkout MVP

# 4. Create your own branch for customizations
git checkout -b "custom-labs-company-name"

# 5. Edit lab files as needed
#    Example: Modify resource names, regions, SKU sizes
#    Edit: delivery_package/labs/*.md

# 6. Commit your changes
git add delivery_package/labs/
git commit -m "customization: modify labs for company standards"

# 7. Push to your fork
git push origin custom-labs-company-name

# 8. Keep synced with main repo
git fetch upstream
git rebase upstream/MVP
```

---

## ⚠️ Important Notes

### Internet Connectivity
- ✅ Labs require stable internet connection
- ✅ Azure CLI needs access to cloud resources
- ✅ If behind corporate proxy, configure: `az config set defaults.location=eastus`

### Cost Management
- ⚠️ **Labs create real Azure resources**
- ⚠️ **Resources incur costs while running**
- ⚠️ **Each lab provides cleanup commands**
- ⚠️ **Execute cleanup after testing**
- 💡 Estimated cost per lab: $5-20 for POC-level testing

### Regional Availability
- ✅ Most labs use `eastus` region (default)
- ✅ To use different region, modify `$location = "westus"`
- ⚠️ Some services (Azure OpenAI) available in limited regions
- ℹ️ Check availability: https://azure.microsoft.com/en-us/global-infrastructure/services/

### Service Limits
- ⚠️ You may hit service quotas in your subscription
- ✓ SETUP_CHECKLIST.md includes quota check commands
- ℹ️ Request quota increases in Azure Portal if needed

---

## 📞 Support & Questions

### First Level Support
1. Check **SETUP_CHECKLIST.md** → validate your environment
2. Check **CUSTOMER_GUIDE.md** → troubleshooting section
3. Check lab document → Troubleshooting section specific to that lab

### Common Questions

**Q: Can I run multiple labs at the same time?**
A: Yes, use different resource groups. Resources from one lab don't affect others.

**Q: How long does each lab take?**
A: 2-3 hours total (including setup, deployment, validation, cleanup)

**Q: Can I modify the labs?**
A: Yes! Fork the repo and customize as needed. Keep the structure for easy maintenance.

**Q: What if lab fails?**
A: Check Azure Portal for detailed errors. Run cleanup to remove partial resources, then try again.

**Q: Can I use this in production?**
A: These are POCs for learning. Production requires: security hardening, high availability, monitoring, documentation, and testing.

---

## 🎓 Learning Path

### For Beginners
1. Start with **Containerize Legacy ASP.NET** lab (simpler cloud concepts)
2. Progress to **Real-Time IoT Analytics** (data flows)
3. Finish with **RAG-Powered Assistant** (advanced AI concepts)

### For Data/Analytics Focus
1. Start with **Real-Time IoT Analytics** lab
2. Customize data ingestion sources
3. Extend with Power BI dashboards

### For AI/ML Focus
1. Start with **RAG-Powered Assistant** lab
2. Customize knowledge sources
3. Explore different embedding models

### For Platform Engineering
1. Start with **Containerize Legacy ASP.NET** lab
2. Build on AKS fundamentals
3. Add CI/CD, monitoring, security layers

---

## ✅ Success Checklist

- ☐ Downloaded delivery package from GitHub
- ☐ Read README.md
- ☐ Read CUSTOMER_QUICKSTART.md
- ☐ Ran SETUP_CHECKLIST.md commands
- ☐ Verified Azure CLI and subscription access
- ☐ Selected first lab to implement
- ☐ Read corresponding POC document
- ☐ Started first lab implementation
- ☐ Completed all lab steps successfully
- ☐ Executed cleanup commands
- ☐ Documented any customizations

---

**Next Steps**: Open `README.md` in the delivery_package/delivery/ directory and begin! 🚀
