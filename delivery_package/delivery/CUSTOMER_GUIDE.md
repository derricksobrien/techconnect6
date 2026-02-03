# Customer Implementation Guide

## Welcome!

This guide helps you understand and execute the Proof of Concept (POC) and Labs to validate your Azure solution architecture.

---

## How This Works

### Phase 1: Understand (POC Documents)

Start with the **Proof of Concept** documents to understand:
- What problem this solves
- Which Azure services are involved
- How components work together
- Architecture patterns used
- Estimated costs and resources needed

**Key Sections in Each POC**:
- ✓ Executive Summary
- ✓ Architecture Overview
- ✓ Prerequisites
- ✓ Deployment Instructions

### Phase 2: Learn (Lab Execution)

The **Labs** provide hands-on experience by:
- Creating actual Azure resources
- Running Azure CLI commands step-by-step
- Validating each step completes successfully
- Understanding the deployment flow
- Testing end-to-end functionality

**Each Lab Includes**:
- Clear objectives for each step
- Copy-paste ready Azure CLI commands
- Validation commands to verify success
- Troubleshooting common issues
- Cleanup to remove resources

---

## Prerequisites

Before starting any lab, ensure you have:

### Required Azure Resources
- ☐ Active Azure subscription
- ☐ Contributor role or higher
- ☐ Sufficient quota for resources

### Local Setup
- ☐ Azure CLI 2.50+ installed
  ```powershell
  # Download from https://aka.ms/azurecli
  az --version  # Verify installation
  ```
  
- ☐ PowerShell 5.1+ (Windows) or Bash (Linux/Mac)
  ```powershell
  $PSVersionTable.PSVersion  # Check version
  ```
  
- ☐ Authenticated with Azure
  ```powershell
  az login
  # Complete the browser-based authentication
  ```

### Optional but Recommended
- ☐ VS Code or preferred editor
- ☐ Git for version control
- ☐ Python 3.10+ (for some labs)

---

## Cost Considerations

### POC Cost Estimates
- **Development/Testing**: $50-200/month
- **Small Workload**: $200-500/month
- **Production-Ready**: Varies by service and usage

### Managing Costs
1. Use appropriate Azure SKU sizes for testing
2. Enable auto-shutdown for VMs
3. Monitor resource utilization
4. Delete unused resources immediately
5. Review cost estimates before deployment

**Cleanup**: All labs include automatic cleanup scripts to remove resources and stop incurring costs.

---

## Lab Execution Workflow

### Before Starting
```powershell
# 1. Open PowerShell as Administrator
# 2. Authenticate with Azure
az login

# 3. Select your subscription
az account set --subscription <subscription-id>
```

### During Lab
1. Copy each command from the lab document
2. Paste into your PowerShell terminal
3. Wait for command to complete
4. Check validation output
5. Move to next step when validation passes

### After Lab
```powershell
# Delete all resources using cleanup commands
az group delete --name $resourceGroup --yes --no-wait

# Verify deletion
az group show --name $resourceGroup
```

---

## Troubleshooting Guide

### "Azure CLI not found"
```powershell
# Install Azure CLI
# Download from: https://aka.ms/azurecli

# Verify installation
az --version
```

### "Authentication failed"
```powershell
# Re-authenticate
az login

# Or use service principal
az login --service-principal -u <app-id> -p <password> --tenant <tenant-id>
```

### "Insufficient quota"
```powershell
# Check current quota
az vm list-usage --location eastus

# Request quota increase in Azure Portal
# Portal > Subscriptions > Usage + quotas > Request increase
```

### "Command timeout or fails"
- Try deploying in different Azure region
- Check Azure service status: [status.azure.com](https://status.azure.com)
- Verify resource group was created: `az group list`
- Review Azure Portal for detailed error messages

---

## Success Criteria

✓ You've successfully completed a lab when:
- All Azure CLI commands execute without errors
- Validation commands return expected results
- You understand the deployed architecture
- You can explain what each service does
- You've successfully cleaned up all resources

---

## Next Steps

### After Lab Completion
1. Review the deployed architecture
2. Explore the resources in Azure Portal
3. Test functionality as described
4. Document any customizations
5. Plan production deployment

### Moving to Production
1. Apply enterprise security policies
2. Enable high availability and disaster recovery
3. Implement monitoring and alerting
4. Document runbooks and procedures
5. Train operations team

### Additional Resources
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Well-Architected Framework](https://learn.microsoft.com/en-us/azure/well-architected/)
- [Azure Best Practices](https://learn.microsoft.com/en-us/azure/fundamentals/)

---

**Ready to get started? Pick a lab and begin!** 🚀
