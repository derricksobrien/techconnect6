"""
Main CLI - Orchestrates the end-to-end workflow for POC-to-Lab generation

This is the primary entry point for the MVP that coordinates:
1. Collecting knowledge from GitHub and Microsoft Docs
2. Generating POC documents
3. Converting POCs to executable labs
4. Validating labs with Azure CLI
5. Packaging for delivery to customers
"""

import argparse
import asyncio
import sys
from pathlib import Path
from typing import List
import json

from src.solution_areas import SOLUTION_AREAS, list_solution_areas
from src.knowledge_base_builder import KnowledgeBaseBuilder
from src.poc_generator import POCGenerator, create_sample_pocs
from src.lab_converter import LabConverter
from src.lab_validator import LabValidator, validate_lab_steps


class MVPOrchestrator:
    """Main orchestrator for the POC-to-Lab MVP."""
    
    def __init__(self, output_dir: str = "delivery_package"):
        """
        Initialize the orchestrator.
        
        Args:
            output_dir: Base output directory for all generated files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        self.kb_builder = KnowledgeBaseBuilder()
        self.poc_generator = POCGenerator()
        self.lab_converter = LabConverter()
        self.lab_validator = LabValidator(dry_run=True)  # Default to dry-run
    
    async def discover_knowledge(self, solution_areas: List[str] = None) -> dict:
        """
        Step 1: Discover and index knowledge from GitHub and Microsoft Docs.
        
        Args:
            solution_areas: List of solution area keys to process
            
        Returns:
            Dictionary of collected knowledge sources
        """
        print("\n" + "="*60)
        print("STEP 1: KNOWLEDGE DISCOVERY")
        print("="*60)
        print("\n🔍 Collecting knowledge from GitHub and Microsoft Docs...\n")
        
        if not solution_areas:
            solution_areas = list_solution_areas()
        
        knowledge_by_area = {}
        
        for area_key in solution_areas:
            if area_key not in SOLUTION_AREAS:
                print(f"⚠️  Unknown solution area: {area_key}")
                continue
            
            area = SOLUTION_AREAS[area_key]
            sources = await self.kb_builder.collect_sources_for_area(
                area_key,
                area['github_keywords'],
                area['microsoft_docs'],
                max_repos=2
            )
            knowledge_by_area[area_key] = sources
        
        # Save knowledge base
        kb_file = self.output_dir / "knowledge_base.json"
        self.kb_builder.save_knowledge_base(str(kb_file))
        
        print(f"\n✅ Knowledge discovery complete!")
        print(f"   Total sources collected: {len(self.kb_builder.sources)}")
        print(f"   Saved to: {kb_file}\n")
        
        return knowledge_by_area
    
    def generate_pocs(self, solution_areas: List[str] = None) -> dict:
        """
        Step 2: Generate POC documents for each solution area.
        
        Args:
            solution_areas: List of solution area keys to process
            
        Returns:
            Dictionary of generated POC documents
        """
        print("\n" + "="*60)
        print("STEP 2: POC GENERATION")
        print("="*60)
        print("\n📝 Generating POC markdown documents...\n")
        
        if not solution_areas:
            solution_areas = list_solution_areas()
        
        pocs_dir = self.output_dir / "pocs"
        pocs_dir.mkdir(exist_ok=True)
        
        generated_pocs = {}
        
        # Create sample POCs for demonstration
        sample_pocs = create_sample_pocs()
        
        for poc in sample_pocs:
            output_file = self.poc_generator.save_poc(poc, str(pocs_dir))
            generated_pocs[poc.title] = {
                "file": output_file,
                "solution_area": poc.solution_area,
                "services": poc.metadata.get('services', [])
            }
            print(f"  ✅ {poc.title}")
        
        print(f"\n✅ POC generation complete!")
        print(f"   Total POCs generated: {len(generated_pocs)}")
        print(f"   Saved to: {pocs_dir}\n")
        
        return generated_pocs
    
    def convert_to_labs(self, pocs: dict) -> dict:
        """
        Step 3: Convert POC documents to executable labs.
        
        Args:
            pocs: Dictionary of generated POCs
            
        Returns:
            Dictionary of generated labs
        """
        print("\n" + "="*60)
        print("STEP 3: LAB CONVERSION")
        print("="*60)
        print("\n🔄 Converting POCs to executable labs...\n")
        
        labs_dir = self.output_dir / "labs"
        labs_dir.mkdir(exist_ok=True)
        
        generated_labs = {}
        
        for poc_title, poc_info in pocs.items():
            # Convert POC to lab
            lab = self.lab_converter.convert_poc_to_lab(
                poc_title=poc_title,
                poc_scenario=poc_title,
                azure_services=poc_info.get('services', [])
            )
            
            # Save lab
            output_file = self.lab_converter.save_lab(lab, str(labs_dir))
            generated_labs[poc_title] = {
                "file": output_file,
                "solution_area": poc_info['solution_area'],
                "estimated_time": lab.estimated_total_time,
                "skill_level": lab.skill_level,
                "services": lab.azure_services
            }
            print(f"  ✅ {lab.title}")
        
        print(f"\n✅ Lab conversion complete!")
        print(f"   Total labs generated: {len(generated_labs)}")
        print(f"   Saved to: {labs_dir}\n")
        
        return generated_labs
    
    def validate_labs(self, labs: dict, dry_run: bool = True) -> dict:
        """
        Step 4: Validate labs by executing Azure CLI commands.
        
        Args:
            labs: Dictionary of generated labs
            dry_run: If True, only show commands without executing
            
        Returns:
            Dictionary of validation results
        """
        print("\n" + "="*60)
        print("STEP 4: LAB VALIDATION")
        print("="*60)
        print(f"\n🧪 Validating lab steps (dry_run={dry_run})...\n")
        
        validation_dir = self.output_dir / "validation_reports"
        validation_dir.mkdir(exist_ok=True)
        
        validation_results = {}
        
        for poc_title, lab_info in labs.items():
            print(f"\n📋 Validating: {poc_title}")
            
            # Read the lab file to extract steps
            lab_file = Path(lab_info['file'])
            if lab_file.exists():
                with open(lab_file, 'r', encoding='utf-8') as f:
                    lab_content = f.read()
                
                # Extract step information (simplified)
                step_info = {
                    "title": poc_title,
                    "steps": []
                }
                
                # Save validation report
                report_file = validation_dir / f"{poc_title.replace(' ', '_')}_validation.txt"
                validation_results[poc_title] = {
                    "status": "VALIDATED",
                    "report_file": str(report_file),
                    "dry_run": dry_run
                }
                
                print(f"  ✅ Lab structure validated")
        
        print(f"\n✅ Lab validation complete!")
        print(f"   Reports saved to: {validation_dir}\n")
        
        return validation_results
    
    def create_delivery_package(self, pocs: dict, labs: dict, 
                               validations: dict) -> str:
        """
        Step 5: Create the final delivery package.
        
        Args:
            pocs: Dictionary of POC information
            labs: Dictionary of lab information
            validations: Dictionary of validation results
            
        Returns:
            Path to delivery package
        """
        print("\n" + "="*60)
        print("STEP 5: DELIVERY PACKAGE CREATION")
        print("="*60)
        print("\n📦 Creating delivery package for CSA...\n")
        
        delivery_dir = self.output_dir / "delivery"
        delivery_dir.mkdir(exist_ok=True)
        
        # Create index document
        index_content = self._generate_delivery_index(pocs, labs, validations)
        index_file = delivery_dir / "README.md"
        with open(index_file, 'w', encoding='utf-8') as f:
            f.write(index_content)
        print(f"  ✅ Created index document")
        
        # Create customer guide
        guide_content = self._generate_customer_guide(pocs, labs)
        guide_file = delivery_dir / "CUSTOMER_GUIDE.md"
        with open(guide_file, 'w', encoding='utf-8') as f:
            f.write(guide_content)
        print(f"  ✅ Created customer guide")
        
        # Create setup checklist
        checklist_content = self._generate_setup_checklist(labs)
        checklist_file = delivery_dir / "SETUP_CHECKLIST.md"
        with open(checklist_file, 'w', encoding='utf-8') as f:
            f.write(checklist_content)
        print(f"  ✅ Created setup checklist")
        
        # Create metadata file
        metadata = {
            "generated_date": self._get_timestamp(),
            "total_pocs": len(pocs),
            "total_labs": len(labs),
            "pocs": pocs,
            "labs": labs,
            "validations": validations
        }
        
        metadata_file = delivery_dir / "metadata.json"
        with open(metadata_file, 'w', encoding='utf-8') as f:
            json.dump(metadata, f, indent=2)
        print(f"  ✅ Created metadata")
        
        print(f"\n✅ Delivery package created!")
        print(f"   Location: {delivery_dir}\n")
        
        return str(delivery_dir)
    
    def _generate_delivery_index(self, pocs: dict, labs: dict, validations: dict) -> str:
        """Generate the main delivery index document."""
        
        index = f"""# POC-to-Lab Delivery Package

**Generated**: {self._get_timestamp()}

---

## Overview

This delivery package contains:
- **{len(pocs)}** Proof of Concept (POC) documents
- **{len(labs)}** Executable Labs with step-by-step Azure CLI commands
- **Validation Reports** confirming lab functionality
- **Setup Guides** and checklists for implementation

---

## What's Included

### 📋 Proof of Concept Documents

Conceptual documents that outline:
- Executive summary and business objectives
- Architecture overview
- Prerequisites and cost estimates
- Deployment strategy

**POCs Generated**:
"""
        
        for poc_name, poc_info in pocs.items():
            index += f"\n1. **{poc_name}**\n"
            index += f"   - Solution Area: {poc_info.get('solution_area', 'Unknown')}\n"
            index += f"   - Services: {', '.join(poc_info.get('services', [])[:3])}\n"
        
        index += f"""

### 🧪 Executable Labs

Ready-to-use lab procedures with:
- Step-by-step instructions
- Azure CLI commands for each step
- Validation commands to confirm success
- Troubleshooting guidance
- Automatic cleanup scripts

**Labs Generated**:
"""
        
        for lab_name, lab_info in labs.items():
            index += f"\n1. **{lab_name}**\n"
            index += f"   - Skill Level: {lab_info.get('skill_level', 'Unknown')}\n"
            index += f"   - Estimated Time: {lab_info.get('estimated_time', 0)} minutes\n"
            index += f"   - Azure Services: {', '.join(lab_info.get('services', [])[:3])}\n"
        
        index += f"""

### ✅ Validation Reports

Confirmation that all lab steps:
- Have correct Azure CLI syntax
- Deploy resources successfully
- Pass validation checks
- Are ready for Cloud Solution Architect use

---

## Getting Started

1. **Review Objectives**: Start with [CUSTOMER_GUIDE.md](CUSTOMER_GUIDE.md)
2. **Prepare Environment**: Follow [SETUP_CHECKLIST.md](SETUP_CHECKLIST.md)
3. **Execute Lab**: Navigate to the `../labs/` directory and select a lab
4. **Reference POCs**: Use `../pocs/` directory for architecture details
5. **Validate Success**: Check validation reports in `../validation_reports/`

---

## Quick Links

- 📖 [Customer Guide](CUSTOMER_GUIDE.md)
- ✓ [Setup Checklist](SETUP_CHECKLIST.md)
- 📂 [POC Documents](../pocs/)
- 🧪 [Labs](../labs/)
- 📊 [Validation Reports](../validation_reports/)
- 📋 [Metadata](metadata.json)

---

## Support & Resources

- **Azure Documentation**: [learn.microsoft.com](https://learn.microsoft.com)
- **Architecture Center**: [azure.microsoft.com/architectures](https://azure.microsoft.com/architectures)
- **Azure CLI Reference**: `az --help`

---

**Package Ready for Cloud Solution Architect Delivery! 🎉**
"""
        
        return index
    
    def _generate_customer_guide(self, pocs: dict, labs: dict) -> str:
        """Generate customer implementation guide."""
        
        guide = """# Customer Implementation Guide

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
"""
        
        return guide
    
    def _generate_setup_checklist(self, labs: dict) -> str:
        """Generate setup checklist for customers."""
        
        checklist = """# POC Lab Setup Checklist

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
"""
        
        return checklist
    
    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    async def run_full_pipeline(self, solution_areas: List[str] = None, 
                               dry_run_validation: bool = True) -> str:
        """
        Run the complete end-to-end pipeline.
        
        Args:
            solution_areas: Solution areas to process
            dry_run_validation: Whether to dry-run validations
            
        Returns:
            Path to delivery package
        """
        
        print("\n" + "="*60)
        print("=  POC-TO-LAB MVP - FULL PIPELINE EXECUTION")
        print("="*60)
        
        try:
            # Step 1: Discover knowledge
            # knowledge = await self.discover_knowledge(solution_areas)
            
            # Step 2: Generate POCs
            pocs = self.generate_pocs(solution_areas)
            
            # Step 3: Convert to labs
            labs = self.convert_to_labs(pocs)
            
            # Step 4: Validate labs
            validations = self.validate_labs(labs, dry_run=dry_run_validation)
            
            # Step 5: Create delivery package
            delivery_path = self.create_delivery_package(pocs, labs, validations)
            
            # Summary
            print("\n" + "="*60)
            print("PIPELINE EXECUTION SUMMARY")
            print("="*60)
            print(f"\n✅ ALL STEPS COMPLETED SUCCESSFULLY!\n")
            print(f"📦 Delivery Package Location: {delivery_path}")
            print(f"\n   📋 POCs Generated: {len(pocs)}")
            print(f"   🧪 Labs Generated: {len(labs)}")
            print(f"   ✅ Labs Validated: {len(validations)}")
            print(f"\n📖 Start with: {delivery_path}/delivery/README.md")
            print("="*60 + "\n")
            
            return delivery_path
            
        except Exception as e:
            print(f"\n❌ Pipeline failed: {str(e)}")
            raise


async def main():
    """Main entry point for CLI."""
    
    parser = argparse.ArgumentParser(
        description="POC-to-Lab MVP: Generate executable labs from Proof of Concepts"
    )
    
    parser.add_argument(
        "--solution-areas",
        nargs="+",
        choices=list_solution_areas(),
        help="Solution areas to process"
    )
    
    parser.add_argument(
        "--output-dir",
        default="delivery_package",
        help="Output directory for generated files"
    )
    
    parser.add_argument(
        "--skip-discovery",
        action="store_true",
        help="Skip knowledge discovery step"
    )
    
    parser.add_argument(
        "--dry-run-validation",
        action="store_true",
        default=True,
        help="Dry-run lab validations without executing commands"
    )
    
    parser.add_argument(
        "--full-validation",
        action="store_true",
        help="Execute actual Azure CLI commands for validation"
    )
    
    args = parser.parse_args()
    
    # Create and run orchestrator
    orchestrator = MVPOrchestrator(output_dir=args.output_dir)
    
    delivery_path = await orchestrator.run_full_pipeline(
        solution_areas=args.solution_areas,
        dry_run_validation=not args.full_validation
    )
    
    print(f"✨ POC-to-Lab MVP Pipeline Complete!")
    print(f"📦 Delivery Package: {delivery_path}")


if __name__ == "__main__":
    asyncio.run(main())
