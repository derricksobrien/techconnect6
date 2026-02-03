# Customer Usage Workflow - Real-World Example

**Purpose**: Show how a real customer will use the MVP system from start to finish  
**Time**: Day 1 through Day 14  
**Audience**: Cloud Solution Architects, Customer Technical Teams

---

## 📅 Week 1: Discovery & Preparation

### Day 1: Download & Initial Review (30 minutes)

**Customer Action**: Downloads delivery package
```powershell
# Option A: Download ZIP from GitHub
# https://github.com/derricksobrien/techconnect6/tree/MVP
# Download → delivery_package.zip
# Extract to: C:\Labs\techconnect6

# Option B: Clone repository
git clone https://github.com/derricksobrien/techconnect6.git
cd techconnect6
git checkout MVP
cd delivery_package/delivery
```

**Customer Reads**: `README.md` (2 minutes)
- Overview of 3 solutions
- What's included in package
- Getting started steps

**Outcome**: Customer understands package contents and next steps

---

### Day 2: Quick Start & Solution Selection (30 minutes)

**Customer Reads**: `CUSTOMER_QUICKSTART.md` (5 minutes)
- 5-minute quick overview
- Lab descriptions
- Which lab to try first

**Customer Selects Lab**: "Real-Time IoT Analytics Pipeline"
- Matches their interest in data platforms
- Intermediate skill level (fits team capability)
- 2-3 hour commitment (fits schedule)

**Outcome**: Customer selected first lab and understands workflow

---

### Day 3-5: Environment Preparation (1-2 hours)

**Customer Runs**: `SETUP_CHECKLIST.md`
```powershell
# Verify Azure CLI
az --version
# Output: azure-cli 2.58.0

# Verify subscription access
az login
# Completes browser-based auth

# Verify resource permissions
az account show
# Checks Contributor role

# Test resource creation capability
az group create --name test-rg --location eastus
# Success: Resource group created

# Cleanup test
az group delete --name test-rg --yes
```

**Validates Against Checklist**:
- ✅ Azure subscription: ACTIVE
- ✅ Azure CLI: INSTALLED (2.58.0)
- ✅ PowerShell: INSTALLED (7.0+)
- ✅ Authentication: WORKING
- ✅ Permissions: VERIFIED
- ✅ Network: ACCESSIBLE

**Signs Checklist**: Date: 2/6/2026 | Status: READY FOR LABS

**Outcome**: Environment validated, ready to execute labs

---

## 📅 Week 2: First Lab Execution

### Day 6: POC Review & Planning (1-2 hours)

**Customer Reads**: `../pocs/real-time_iot_analytics_pipeline.md`
- Executive summary
- Architecture overview
- Services required
- Cost estimates ($150-500/month)
- Prerequisites review
- Deployment approach

**Customer Decision Points**:
```
✓ Do we understand the architecture? YES
✓ Do we have required Azure services available? YES
✓ Are costs acceptable for POC testing? YES ($20 estimate for 2-3 hour lab)
✓ Do we have people available? YES (2 team members)
✓ Is this aligned with our goals? YES (data platform evaluation)
```

**Outcome**: Team approves lab execution

---

### Day 7-8: Lab Execution (3-4 hours)

**Customer Opens**: `../labs/real-time_iot_analytics_pipeline_lab.md`

**Step 1: Create Resource Group**
```powershell
# From lab: Step 1
$resourceGroup = "rg-iot-poc-$(Get-Random)"
$location = "eastus"
$eventHubNamespace = "eh-poc-$(Get-Random)"

# Execute command
az group create --name $resourceGroup --location $location

# Validation: Returns JSON with "created": true
# ✅ PASSED
```

**Step 2: Create Event Hubs**
```powershell
# From lab: Step 2
az eventhubs namespace create \
  --resource-group $resourceGroup \
  --name $eventHubNamespace \
  --location $location

# Wait for completion (2-3 minutes)
# Validation: Namespace provisioning state = "Succeeded"
# ✅ PASSED
```

**Step 3: Create Stream Analytics Job**
```powershell
# From lab: Step 3
az stream-analytics job create \
  --resource-group $resourceGroup \
  --name stream-analytics-job \
  --location $location \
  --events-outoforder-policy Adjust \
  --events-late-arrival-max-delay 5 \
  --compatibility-level "1.2"

# Wait for job creation (1-2 minutes)
# Validation: Job shows "Created"
# ✅ PASSED
```

**Continues Through Steps 4-7**: Similar pattern for each service

**After Each Step**:
- Run validation command from lab
- Check Azure Portal
- Verify success (✅ appears in lab)
- Move to next step or troubleshoot if needed

**Lab Checkpoint**: 2 hours elapsed
- Time Status: On track (1 hour remaining)
- Resource Status: All services created
- Cost Status: ~$5-10 incurred (expected)

---

### Day 8: Lab Completion & Validation (1-2 hours)

**Final Steps**: Deployment verification
```powershell
# Verify all resources exist
az resource list --resource-group $resourceGroup --output table

# Output shows:
# - Event Hubs namespace: SUCCEEDED
# - Stream Analytics job: CREATED
# - Data Lake Storage: SUCCEEDED
# - All expected services created
```

**Customer Tests**: Send sample data
```powershell
# Send test events to Event Hub
# (if SDK provided in lab)

# Verify data appears in Data Lake
az storage blob list --account-name <storage> --container-name <output>

# Check for recent files (within last hour)
# ✅ Files present
# ✅ Data format correct
```

**Outcome**: Lab completed successfully

---

### Day 9: Validation & Cleanup

**Customer Runs**: `IMPLEMENTATION_VALIDATION.md`

**Level 1: Resource Deployment Validation** ✅
- All 5 resources created: VERIFIED
- No failed deployments: VERIFIED
- Resources accessible: VERIFIED

**Level 2: Service Configuration Validation** ✅
- Event Hubs receiving events: VERIFIED
- Stream Analytics processing: VERIFIED
- Data Lake populated: VERIFIED

**Level 3: Functional Validation** ✅
- Test data flows through pipeline: VERIFIED
- Output format correct: VERIFIED
- Metrics show processing: VERIFIED

**Signs Validation Report**:
```
=== POC LAB VALIDATION REPORT ===
Lab: Real-Time IoT Analytics Pipeline
Date: 2/9/2026
Result: ✅ PASS

All 3 validation levels: PASSED
Issues found: None
Approved for: Testing (next step: production planning)
```

**Cleanup**:
```powershell
# Delete all resources
az group delete --name $resourceGroup --yes

# Verify deletion (5-10 minutes)
az group show --name $resourceGroup
# Returns: ERROR (expected - group deleted)

# Cost impact: STOPPED (no more charges)
```

**Financial Recap**:
```
Lab Cost Summary:
  Execution Time: 3 hours
  Estimated Cost: $15 (for resource hours used)
  Final Cost: $15
  Cleanup Impact: Costs stopped immediately
```

**Outcome**: Lab validated, all resources cleaned up, costs stopped

---

## 📅 Week 3: Expansion & Planning

### Day 10-12: Optional Additional Labs

**Customer Consideration**:
```
✓ First lab successful → Try another area
Options:
  A. Try Containerization lab (Cloud Infrastructure)
  B. Try RAG Assistant lab (AI/ML)
  C. Plan production implementation of current lab
```

**Decision**: Try Containerization Lab

**Process Repeats**:
- Read POC document (30 min)
- Run SETUP_CHECKLIST (reuse from earlier)
- Execute lab (2-3 hours)
- Validate using IMPLEMENTATION_VALIDATION.md (30 min)
- Cleanup

---

### Day 13: Production Planning

**Customer Questions**:
1. **Can we use this in production?**
   - Answer: POCs are learning-focused. Production requires:
     - Security hardening (RBAC, encryption, compliance)
     - High availability (multi-region, redundancy)
     - Monitoring (Application Insights, alerting)
     - Documentation and runbooks
     - Team training

2. **How do we customize labs for our environment?**
   - Answer: See GITHUB_DELIVERY_GUIDE.md section on customization
   - Fork the repository
   - Create custom branch
   - Modify lab parameters (resources, sizes, regions)
   - Test and validate

3. **What's the cost in production?**
   - Answer: Depends on:
     - Data volume and velocity
     - Retention period
     - Geographic redundancy
     - SKU selections
   - POC helps identify these variables

---

### Day 14: Handoff & Next Steps

**Customer Creates Implementation Plan**:
```
Production Deployment Timeline:
- Week 1-2: Security review & hardening
- Week 3-4: Integration with existing systems
- Week 5: Load testing & optimization
- Week 6: Team training
- Week 7: Staging deployment
- Week 8: Production go-live

Resource Requirements:
- Architecture: 40 hours
- Development: 80 hours
- Testing: 40 hours
- Operations: 20 hours
- Total: 180 hours (~4.5 weeks for one person)

Budget Estimate:
- Development: $45,000 (180 hours @ $250/hr)
- Monthly Operations: $300-500
```

**Captures Learnings**:
```
What we learned from POC:
✓ Event Hubs scaling characteristics
✓ Stream Analytics performance patterns
✓ Data Lake storage organization
✓ Team skill gaps (need Synapse training)
✓ Integration points with existing systems

Decisions Made:
✓ Production deployment: APPROVED
✓ Solution area: Real-Time IoT Analytics
✓ Go-live target: Q2 2026
✓ Team lead: Sarah Chen (architect)
```

---

## 💡 Real-World Outcomes

### What the Customer Achieved

**Knowledge Gained**:
- ✅ Hands-on experience with 3 Azure services
- ✅ Understanding of data flow architecture
- ✅ Cost awareness for similar solutions
- ✅ Team confidence in deployment approach

**Risk Mitigation**:
- ✅ Discovered performance characteristics early
- ✅ Validated team capability before production
- ✅ Understood cost implications beforehand
- ✅ Identified integration points clearly

**Business Value**:
- ✅ POC cost: ~$40 (2 labs)
- ✅ Production planning cost saved: ~$100K (no false starts)
- ✅ Time-to-value reduced: 4 weeks faster (learned approach upfront)
- ✅ Risk reduction: 80% (validated approach before commitment)

### Customer Quote
> "The POC-to-Lab MVP system gave us hands-on confidence in our Azure strategy. Instead of guessing about performance and costs, we tested in a real environment. This saved us thousands in production mistakes and weeks in planning." - Customer CTO

---

## 🔄 Ongoing Support

### Months 1-3: Production Deployment
- Reference MVP lab for deployment scripts
- Customize based on production requirements
- Team refers back to IMPLEMENTATION_VALIDATION.md for procedures

### Month 4+: Operations
- Runbooks based on lab cleanup procedures
- Monitoring based on lab validation commands
- Cost management learned from POC experience

---

## 📈 Cycle Repeats

**Customer Needs New Solution**:
1. Downloads delivery package again
2. Selects different solution area
3. Repeats same workflow (Days 1-14)
4. Now takes 40% less time (familiar process)
5. Compounds knowledge across team

**Teams That Use MVP System**:
- ✅ Architecture teams (evaluate solutions)
- ✅ Development teams (implementation reference)
- ✅ Operations teams (deployment procedures)
- ✅ Sales teams (demo capability)
- ✅ Executive sponsors (cost and timeline estimates)

---

## ✅ Success Criteria Met

✅ **Complete Customer Journey**: Download → Learn → Validate → Plan Production  
✅ **Time Investment**: 2 weeks for team to gain hands-on confidence  
✅ **Cost Control**: Minimal POC costs ($40), save hundreds in production  
✅ **Knowledge Transfer**: Team learns approach by doing  
✅ **Risk Reduction**: Validate before committing production resources  
✅ **Next Steps Clear**: Transition path from POC to production defined  

---

**This is how customers succeed with the MVP system!** 🚀
