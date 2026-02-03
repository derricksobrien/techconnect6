"""
Lab Converter - Transforms POC documents into executable labs with step-by-step instructions

Converts POC markdown documents into detailed, testable lab procedures with
Azure CLI commands that can be validated and executed.
"""

import re
import json
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime


@dataclass
class LabStep:
    """Represents a single lab step."""
    step_number: int
    title: str
    objective: str
    commands: List[str]
    validation_command: Optional[str]
    expected_output: str
    estimated_duration_minutes: int
    prerequisites: List[str]


@dataclass
class Lab:
    """Represents a complete lab."""
    title: str
    solution_area: str
    scenario: str
    description: str
    estimated_total_time: int
    steps: List[LabStep]
    azure_services: List[str]
    skill_level: str  # Beginner, Intermediate, Advanced
    cleanup_commands: List[str]


class LabConverter:
    """Converts POC documents to executable labs."""
    
    def __init__(self):
        """Initialize lab converter."""
        self.lab_templates = {
            "aks_deployment": self._create_aks_lab_template,
            "synapse_analytics": self._create_synapse_lab_template,
            "openai_rag": self._create_openai_rag_lab_template,
            "cosmosdb_setup": self._create_cosmosdb_lab_template,
            "event_hub_stream": self._create_event_hub_lab_template,
        }
    
    def _create_aks_lab_template(self) -> Lab:
        """Create AKS deployment lab template."""
        return Lab(
            title="Deploy Container Application to Azure Kubernetes Service (AKS)",
            solution_area="Cloud Infrastructure",
            scenario="Containerize and Deploy ASP.NET Application",
            description="Learn how to deploy containerized applications to AKS with networking and monitoring",
            estimated_total_time=120,
            skill_level="Intermediate",
            azure_services=["AKS", "Container Registry", "Virtual Network", "Application Insights"],
            steps=[
                LabStep(
                    step_number=1,
                    title="Create Azure Resource Group",
                    objective="Set up the resource group for all POC resources",
                    commands=[
                        "# Set variables",
                        "$resourceGroup = 'rg-aks-poc-$(Get-Random -Minimum 1000 -Maximum 9999)'",
                        "$location = 'eastus'",
                        "$acrName = 'acr$(Get-Random -Minimum 10000 -Maximum 99999)'",
                        "",
                        "# Create resource group",
                        "az group create --name $resourceGroup --location $location"
                    ],
                    validation_command="az group show --name $resourceGroup",
                    expected_output="Resource group created successfully with status 'Succeeded'",
                    estimated_duration_minutes=5,
                    prerequisites=["Azure CLI installed", "Azure subscription", "Appropriate RBAC role"]
                ),
                LabStep(
                    step_number=2,
                    title="Create Azure Container Registry",
                    objective="Build a private registry for container images",
                    commands=[
                        "# Create container registry",
                        "az acr create \\",
                        "  --resource-group $resourceGroup \\",
                        "  --name $acrName \\",
                        "  --sku Basic \\",
                        "  --admin-enabled true"
                    ],
                    validation_command="az acr show --name $acrName --resource-group $resourceGroup",
                    expected_output="Container registry created with status 'Succeeded'",
                    estimated_duration_minutes=10,
                    prerequisites=["Resource group exists", "Unique ACR name"]
                ),
                LabStep(
                    step_number=3,
                    title="Create AKS Cluster",
                    objective="Deploy an AKS cluster with proper networking configuration",
                    commands=[
                        "# Create AKS cluster",
                        "$aksClusterName = 'aks-poc-$(Get-Random -Minimum 1000 -Maximum 9999)'",
                        "",
                        "az aks create \\",
                        "  --resource-group $resourceGroup \\",
                        "  --name $aksClusterName \\",
                        "  --node-count 3 \\",
                        "  --vm-set-type VirtualMachineScaleSets \\",
                        "  --load-balancer-sku standard \\",
                        "  --enable-managed-identity \\",
                        "  --network-plugin azure \\",
                        "  --tier standard"
                    ],
                    validation_command="az aks show --name $aksClusterName --resource-group $resourceGroup",
                    expected_output="AKS cluster provisioned with state 'Succeeded'",
                    estimated_duration_minutes=30,
                    prerequisites=["ACR exists", "Resource quota sufficient"]
                ),
                LabStep(
                    step_number=4,
                    title="Configure kubectl and Verify Cluster",
                    objective="Set up kubectl credentials and verify cluster connectivity",
                    commands=[
                        "# Get AKS credentials",
                        "az aks get-credentials \\",
                        "  --resource-group $resourceGroup \\",
                        "  --name $aksClusterName \\",
                        "  --overwrite-existing",
                        "",
                        "# Verify cluster nodes",
                        "kubectl get nodes"
                    ],
                    validation_command="kubectl cluster-info",
                    expected_output="Kubernetes cluster is running. You should see API server and CoreDNS information",
                    estimated_duration_minutes=10,
                    prerequisites=["AKS cluster exists", "kubectl installed"]
                ),
                LabStep(
                    step_number=5,
                    title="Deploy Sample Application",
                    objective="Deploy a sample application to verify cluster functionality",
                    commands=[
                        "# Create deployment manifest",
                        "$deploymentManifest = @'",
                        "apiVersion: apps/v1",
                        "kind: Deployment",
                        "metadata:",
                        "  name: sample-app",
                        "spec:",
                        "  replicas: 3",
                        "  selector:",
                        "    matchLabels:",
                        "      app: sample-app",
                        "  template:",
                        "    metadata:",
                        "      labels:",
                        "        app: sample-app",
                        "    spec:",
                        "      containers:",
                        "      - name: app",
                        "        image: mcr.microsoft.com/azuredocs/aks-helloworld:latest",
                        "        ports:",
                        "        - containerPort: 80",
                        "'@",
                        "",
                        "# Apply manifest",
                        "$deploymentManifest | kubectl apply -f -"
                    ],
                    validation_command="kubectl get deployments",
                    expected_output="sample-app deployment should show READY: 3/3",
                    estimated_duration_minutes=10,
                    prerequisites=["kubectl configured", "AKS cluster running"]
                ),
                LabStep(
                    step_number=6,
                    title="Expose Application with Service",
                    objective="Create a service to expose the application",
                    commands=[
                        "# Create service manifest",
                        "$serviceManifest = @'",
                        "apiVersion: v1",
                        "kind: Service",
                        "metadata:",
                        "  name: sample-app-service",
                        "spec:",
                        "  type: LoadBalancer",
                        "  ports:",
                        "  - port: 80",
                        "    targetPort: 80",
                        "  selector:",
                        "    app: sample-app",
                        "'@",
                        "",
                        "# Apply service",
                        "$serviceManifest | kubectl apply -f -"
                    ],
                    validation_command="kubectl get service sample-app-service",
                    expected_output="Service should show EXTERNAL-IP and be accessible from browser",
                    estimated_duration_minutes=5,
                    prerequisites=["Deployment exists"]
                ),
                LabStep(
                    step_number=7,
                    title="Cleanup Resources",
                    objective="Remove all resources to avoid ongoing costs",
                    commands=[
                        "# Delete all resources",
                        "az group delete \\",
                        "  --name $resourceGroup \\",
                        "  --yes \\",
                        "  --no-wait"
                    ],
                    validation_command="az group show --name $resourceGroup",
                    expected_output="Resource group will be deleted",
                    estimated_duration_minutes=5,
                    prerequisites=["All testing complete"]
                )
            ],
            cleanup_commands=[
                "kubectl delete all --all",
                "az aks delete --name $aksClusterName --resource-group $resourceGroup --yes",
                "az group delete --name $resourceGroup --yes --no-wait"
            ]
        )
    
    def _create_synapse_lab_template(self) -> Lab:
        """Create Synapse Analytics lab template."""
        return Lab(
            title="Build Real-Time Analytics with Azure Synapse",
            solution_area="Data & Analytics",
            scenario="IoT Data Analytics Pipeline",
            description="Create a real-time analytics solution using Synapse Analytics",
            estimated_total_time=90,
            skill_level="Intermediate",
            azure_services=["Synapse Analytics", "Data Lake Storage", "Event Hubs"],
            steps=[
                LabStep(
                    step_number=1,
                    title="Create Storage Account",
                    objective="Set up Data Lake Storage for the analytics pipeline",
                    commands=[
                        "$storageAccountName = 'stor$(Get-Random -Minimum 100000 -Maximum 999999)'",
                        "",
                        "az storage account create \\",
                        "  --resource-group $resourceGroup \\",
                        "  --name $storageAccountName \\",
                        "  --kind StorageV2 \\",
                        "  --access-tier Hot"
                    ],
                    validation_command="az storage account show --name $storageAccountName --resource-group $resourceGroup",
                    expected_output="Storage account created with status 'Succeeded'",
                    estimated_duration_minutes=5,
                    prerequisites=["Resource group exists"]
                ),
                LabStep(
                    step_number=2,
                    title="Create Synapse Workspace",
                    objective="Deploy Azure Synapse workspace with SQL pool",
                    commands=[
                        "$synapseName = 'syn-poc-$(Get-Random -Minimum 1000 -Maximum 9999)'",
                        "",
                        "az synapse workspace create \\",
                        "  --resource-group $resourceGroup \\",
                        "  --name $synapseName \\",
                        "  --storage-account $storageAccountName \\",
                        "  --file-system 'synapse' \\",
                        "  --sql-admin-login-user 'sqladmin' \\",
                        "  --sql-admin-login-password 'P@ssw0rd$(Get-Random -Minimum 1000 -Maximum 9999)'"
                    ],
                    validation_command="az synapse workspace show --name $synapseName --resource-group $resourceGroup",
                    expected_output="Synapse workspace created successfully",
                    estimated_duration_minutes=15,
                    prerequisites=["Storage account exists"]
                )
            ],
            cleanup_commands=[
                "az synapse workspace delete --name $synapseName --resource-group $resourceGroup --yes",
                "az group delete --name $resourceGroup --yes --no-wait"
            ]
        )
    
    def _create_openai_rag_lab_template(self) -> Lab:
        """Create OpenAI RAG lab template."""
        return Lab(
            title="Build a Retrieval-Augmented Generation (RAG) Solution",
            solution_area="AI & Machine Learning",
            scenario="Create an Organization-Specific AI Assistant",
            description="Build a RAG solution using Azure OpenAI and AI Search",
            estimated_total_time=75,
            skill_level="Intermediate",
            azure_services=["Azure OpenAI", "AI Search", "App Service", "Key Vault"],
            steps=[],
            cleanup_commands=[]
        )
    
    def _create_cosmosdb_lab_template(self) -> Lab:
        """Create Cosmos DB lab template."""
        return Lab(
            title="Deploy and Query Azure Cosmos DB",
            solution_area="Data & Analytics",
            scenario="Global Data Replication and NoSQL Database",
            description="Learn to deploy and use Cosmos DB for global scale",
            estimated_total_time=60,
            skill_level="Intermediate",
            azure_services=["Cosmos DB", "Virtual Network"],
            steps=[],
            cleanup_commands=[]
        )
    
    def _create_event_hub_lab_template(self) -> Lab:
        """Create Event Hub streaming lab template."""
        return Lab(
            title="Real-Time Event Processing with Event Hubs",
            solution_area="Data & Analytics",
            scenario="IoT and Stream Processing",
            description="Build a real-time event processing solution",
            estimated_total_time=90,
            skill_level="Intermediate",
            azure_services=["Event Hubs", "Stream Analytics", "Storage"],
            steps=[],
            cleanup_commands=[]
        )
    
    def convert_poc_to_lab(self, poc_title: str, poc_scenario: str, 
                          azure_services: List[str]) -> Lab:
        """
        Convert a POC document to an executable lab.
        
        Args:
            poc_title: Title from POC document
            poc_scenario: Scenario description
            azure_services: List of Azure services used
            
        Returns:
            Lab object with step-by-step instructions
        """
        # Determine which template to use based on services
        if "AKS" in azure_services or "Kubernetes" in azure_services:
            return self._create_aks_lab_template()
        elif "Synapse" in azure_services or "Stream Analytics" in azure_services:
            return self._create_synapse_lab_template()
        elif "OpenAI" in azure_services or "AI Search" in azure_services:
            return self._create_openai_rag_lab_template()
        elif "Cosmos DB" in azure_services:
            return self._create_cosmosdb_lab_template()
        elif "Event Hubs" in azure_services:
            return self._create_event_hub_lab_template()
        else:
            # Generic lab creation
            return Lab(
                title=poc_title,
                solution_area="General",
                scenario=poc_scenario,
                description=f"Lab for {poc_scenario}",
                estimated_total_time=120,
                skill_level="Intermediate",
                azure_services=azure_services,
                steps=[],
                cleanup_commands=[]
            )
    
    def generate_lab_markdown(self, lab: Lab) -> str:
        """
        Generate markdown content for a lab.
        
        Args:
            lab: Lab object
            
        Returns:
            Markdown content string
        """
        
        markdown = f"""# Lab: {lab.title}

**Solution Area**: {lab.solution_area}  
**Scenario**: {lab.scenario}  
**Skill Level**: {lab.skill_level}  
**Estimated Time**: {lab.estimated_total_time} minutes  
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  

---

## Overview

{lab.description}

### Azure Services Used
"""
        
        for service in lab.azure_services:
            markdown += f"- **{service}**\n"
        
        markdown += f"""
### Lab Objectives

After completing this lab, you will be able to:
"""
        
        for i, step in enumerate(lab.steps[:3], 1):
            markdown += f"{i}. {step.objective}\n"
        
        markdown += f"""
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

"""
        
        for step in lab.steps:
            markdown += f"""### Step {step.step_number}: {step.title}

**Objective**: {step.objective}  
**Estimated Time**: {step.estimated_duration_minutes} minutes  

**Prerequisites**:
"""
            for prereq in step.prerequisites:
                markdown += f"- {prereq}\n"
            
            markdown += f"""
**Commands**:

```powershell
{chr(10).join(step.commands)}
```

**Validation**:

```azure-cli
{step.validation_command}
```

**Expected Output**:
> {step.expected_output}

---

"""
        
        markdown += f"""## Cleanup

To avoid ongoing costs, delete all resources using these commands:

```powershell
{chr(10).join(lab.cleanup_commands)}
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
"""
        
        return markdown
    
    def save_lab(self, lab: Lab, output_dir: str = "labs") -> str:
        """
        Save lab as markdown file.
        
        Args:
            lab: Lab object to save
            output_dir: Output directory path
            
        Returns:
            Path to saved file
        """
        import os
        
        os.makedirs(output_dir, exist_ok=True)
        
        # Create filename from lab title
        filename = lab.title.lower().replace(" ", "_").replace("/", "-")
        filepath = os.path.join(output_dir, f"{filename}_lab.md")
        
        markdown_content = self.generate_lab_markdown(lab)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        print(f"✅ Lab saved to {filepath}")
        return filepath


if __name__ == "__main__":
    converter = LabConverter()
    
    # Create and save AKS lab
    aks_lab = converter._create_aks_lab_template()
    output_path = converter.save_lab(aks_lab)
    print(f"✅ AKS Lab created: {output_path}")
