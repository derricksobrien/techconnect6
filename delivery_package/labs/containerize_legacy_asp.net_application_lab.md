# Lab: Containerize Legacy ASP.NET Application

**Solution Area**: General  
**Scenario**: Containerize Legacy ASP.NET Application  
**Skill Level**: Intermediate  
**Estimated Time**: 120 minutes  
**Generated**: 2026-02-03 09:10:08  

---

## Overview

Lab for Containerize Legacy ASP.NET Application

### Azure Services Used
- **Azure Container Registry**
- **Azure Kubernetes Service (AKS)**
- **Azure SQL Database**
- **Azure Application Insights**
- **Azure Virtual Network**

### Lab Objectives

After completing this lab, you will be able to:

---

## Prerequisites

Before starting this lab, ensure you have:

- Azure subscription with appropriate permissions (Contributor role or higher)
- Azure CLI 2.50+ installed and authenticated: `az login`
- PowerShell 7.0+ (for Windows users) or Bash (Linux/Mac)
- For Kubernetes labs: kubectl installed
- Text editor or IDE for editing configuration files
- Estimated setup time: 15-20 minutes

### Resource Estimates

- **Estimated Monthly Cost**: $150-500 (depending on usage)
- **Cleanup**: All resources should be deleted after lab completion
- **Time to Delete**: 5-15 minutes

---

## Lab Steps

## Cleanup

To avoid ongoing costs, delete all resources using these commands:

```powershell

```

**Estimated cleanup time**: 5-10 minutes

---

## Troubleshooting

### Common Issues

#### Issue: Resource quota exceeded
**Solution**: Check your subscription quota with `az vm list-usage --location <region>`. Try deploying in a different region or request a quota increase.

#### Issue: Authentication failed
**Solution**: Run `az login` to authenticate with Azure CLI. Verify your account has the required permissions.

#### Issue: Deployment timeout
**Solution**: Some operations take longer than expected. Wait a few more minutes or check the Azure Portal for deployment status.

### Support Resources

- [Azure CLI Documentation](https://learn.microsoft.com/cli/azure/)
- [Azure Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/)
- [Azure Support](https://portal.azure.com/#blade/Microsoft_Azure_Support/HelpAndSupportBlade)

---

## Next Steps

1. **Review the deployment**: Check your resources in the Azure Portal
2. **Explore further**: Modify configurations and observe the impact
3. **Plan production**: Consider high availability, disaster recovery, and security
4. **Learn more**: Explore related Azure services and patterns

---

**Lab completed successfully! 🎉**
