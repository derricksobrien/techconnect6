# POC Lab Setup Checklist

Use this checklist to ensure your environment is properly configured before starting any lab.

---

## Pre-Requisite Checks

### Azure Subscription
- [ ] Active Azure subscription
- [ ] Access to subscription confirmed
- [ ] Contributor role or higher assigned
- [ ] Account can create resources without approval

### Azure Resource Quotas
- [ ] Checked regional VM quotas
- [ ] Verified enough vCPU quota available
- [ ] Confirmed storage capacity available
- [ ] Network resources quota sufficient

### Local Environment - Windows
- [ ] Windows 10/11 installed
- [ ] PowerShell 5.1+ available
  ```powershell
  $PSVersionTable.PSVersion
  ```
- [ ] Administrator access to computer
- [ ] Internet connectivity (no proxy blocks)

### Local Environment - Linux/Mac
- [ ] Bash shell available
- [ ] PowerShell 7.0+ installed (optional)
  ```bash
  pwsh --version
  ```
- [ ] Sudo access for installations

---

## Software Installation

### Azure CLI
- [ ] Azure CLI 2.50+ downloaded
  ```
  https://aka.ms/azurecli
  ```
- [ ] Installation completed
- [ ] Command available in terminal
  ```powershell
  az --version
  ```

### Git (Optional)
- [ ] Git installed
- [ ] Can clone repositories
  ```powershell
  git --version
  ```

### Python 3.10+ (Only for Python-based labs)
- [ ] Python 3.10 or higher installed
- [ ] Python in PATH
  ```powershell
  python --version
  ```

---

## Azure Authentication

### Login
- [ ] Ran `az login` command
- [ ] Browser authentication completed
- [ ] Command shows your account details

### Subscription Selection
- [ ] Listed available subscriptions
  ```powershell
  az account list --output table
  ```
- [ ] Selected correct subscription
  ```powershell
  az account set --subscription <subscription-id>
  ```
- [ ] Current subscription confirmed
  ```powershell
  az account show
  ```

### Access Verification
- [ ] Can list resource groups
  ```powershell
  az group list
  ```
- [ ] Can create resources (test with `az group create`)

---

## Lab-Specific Preparation

### For AKS Labs
- [ ] kubectl installed (Kubernetes CLI)
  ```
  https://kubernetes.io/docs/tasks/tools/
  ```
- [ ] kubectl version 1.25+
  ```powershell
  kubectl version --client
  ```
- [ ] Docker Desktop installed (for building images, optional)

### For Data Analytics Labs
- [ ] Python 3.10+ installed
- [ ] pip package manager available
- [ ] Azure Python SDK packages available

### For AI/ML Labs
- [ ] Azure OpenAI service already provisioned
- [ ] OpenAI API key available
- [ ] Model deployment ID noted

---

## Environment Variables Setup

### Windows PowerShell
```powershell
# Add these to your profile or set before each lab session
$env:AZURE_SUBSCRIPTION_ID = '<your-subscription-id>'
$env:AZURE_LOCATION = 'eastus'
$env:AZURE_RESOURCE_GROUP_PREFIX = 'rg-'
```

### Linux/Mac Bash
```bash
export AZURE_SUBSCRIPTION_ID='<your-subscription-id>'
export AZURE_LOCATION='eastus'
export AZURE_RESOURCE_GROUP_PREFIX='rg-'
```

---

## Accessibility & Performance

### Network
- [ ] Can access Azure Portal (https://portal.azure.com)
- [ ] Can access Microsoft Docs (https://learn.microsoft.com)
- [ ] Can download files from internet
- [ ] No VPN/Proxy blocking Azure

### Machine Resources
- [ ] 4+ GB RAM available
- [ ] 10+ GB free disk space
- [ ] Stable internet connection
- [ ] No corporate firewalls blocking Azure

### Browser (for Azure Portal)
- [ ] Modern browser (Chrome, Edge, Safari, Firefox)
- [ ] JavaScript enabled
- [ ] Cookies enabled
- [ ] Can see Portal dashboard

---

## Quick Validation Commands

Run these commands to validate your setup:

```powershell
# Test Azure CLI
az --version

# Test authentication
az account show

# Test subscription access
az group list --output table

# Test resource creation capability
az group create --name test-rg-$$((RANDOM)) --location eastus
az group delete --name test-rg-* --yes

# Test kubectl (if applicable)
kubectl version --client
```

---

## Troubleshooting

### "Command not found"
- **Azure CLI**: Reinstall from https://aka.ms/azurecli
- **PowerShell**: Ensure PowerShell is in PATH
- **kubectl**: Install from https://kubernetes.io/docs/tasks/tools/

### "Access Denied"
- Confirm you're logged in: `az account show`
- Check your role: `az role assignment list --assignee <your-email>`
- Request appropriate RBAC role from subscription owner

### "Network Connection Failed"
- Check internet connection: `ping 8.8.8.8`
- Check Azure Portal access: Browse to https://portal.azure.com
- Disable VPN temporarily and retry
- Check corporate proxy settings

---

## Final Sign-Off

Once you've checked all items above:

**Date Completed**: ______________

**Completed By**: ______________

**Ready for Labs**: ☐ YES ☐ NO

**Next Step**: Choose a lab from the delivery package and begin! 🚀

---

**Questions?** Review the lab-specific troubleshooting sections or contact support.
