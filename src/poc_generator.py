"""
POC Generator - Creates Proof of Concept markdown documents from indexed knowledge

Takes the knowledge base and generates structured POC documents for a solution area,
including objectives, architecture, prerequisites, and step-by-step instructions.
"""

import json
from typing import List, Dict, Optional
from datetime import datetime
from dataclasses import dataclass


@dataclass
class POCDocument:
    """Represents a generated POC document."""
    title: str
    solution_area: str
    generated_date: str
    content: str
    metadata: Dict


class POCGenerator:
    """Generates POC markdown documents from knowledge base."""
    
    def __init__(self, knowledge_base_path: Optional[str] = None):
        """
        Initialize POC Generator.
        
        Args:
            knowledge_base_path: Path to JSON knowledge base file
        """
        self.knowledge_base = []
        if knowledge_base_path:
            self.load_knowledge_base(knowledge_base_path)
    
    def load_knowledge_base(self, filepath: str) -> None:
        """Load knowledge base from JSON file."""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            self.knowledge_base = data.get('sources', [])
            print(f"✅ Loaded {len(self.knowledge_base)} knowledge sources")
        except FileNotFoundError:
            print(f"⚠️ Knowledge base not found at {filepath}")
    
    def _generate_executive_summary(self, solution_area: str, 
                                   scenario: str, services: List[str]) -> str:
        """Generate executive summary section."""
        service_list = ", ".join(services[:5])
        
        return f"""## Executive Summary

This Proof of Concept demonstrates a practical implementation of **{scenario}** using Azure services.

**Key Azure Services:**
- {chr(10).join([f"- {service}" for service in services[:5]])}

**POC Objectives:**
1. Validate the feasibility of the solution approach
2. Identify Azure services required and their configuration
3. Demonstrate key functionality with example data/workload
4. Document prerequisites, costs, and operational considerations
5. Provide a foundation for production deployment
"""
    
    def _generate_architecture_section(self, services: List[str]) -> str:
        """Generate architecture overview section."""
        return f"""## Architecture Overview

### Components

```
┌─────────────────────────────────────────────────────────┐
│                   POC Architecture                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Clients/Users                                         │
│         ↓                                               │
│  {services[0] if services else 'API Layer'}                     │
│         ↓                                               │
│  {services[1] if len(services) > 1 else 'Data Processing'}      │
│         ↓                                               │
│  {services[2] if len(services) > 2 else 'Storage'}             │
│         ↓                                               │
│  Monitoring & Analytics                                │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Data Flow

1. **Input**: Data ingestion from configured source(s)
2. **Processing**: Transformation and enrichment using Azure services
3. **Storage**: Persistent storage in selected Azure data service
4. **Analysis**: Querying, analysis, and visualization
5. **Output**: Results delivered to consumers/dashboards
"""
    
    def _generate_prerequisites_section(self, services: List[str]) -> str:
        """Generate prerequisites section."""
        prereqs = """## Prerequisites

### Azure Resources Required
"""
        for service in services[:6]:
            prereqs += f"- ☐ **{service}** (deployed and configured)\n"
        
        prereqs += """
### Local Tools & Environment
- ☐ **Azure CLI 2.50+** (latest version)
- ☐ **PowerShell 7.0+** or **Bash**
- ☐ **Python 3.10+** (if using Python samples)
- ☐ **Git** for version control
- ☐ **Azure account** with Contributor role or higher
- ☐ **Appropriate API keys/connection strings** (will be provided during setup)

### Estimated Time
- **Setup**: 30-45 minutes
- **Execution**: 60-90 minutes
- **Total**: 2-2.5 hours
"""
        return prereqs
    
    def _generate_deployment_section(self, solution_area: str) -> str:
        """Generate deployment instructions section."""
        return f"""## Deployment Instructions

### Phase 1: Environment Setup

```powershell
# 1. Define variables
$resourceGroup = "rg-{solution_area[:3]}-poc-$(Get-Random -Minimum 1000 -Maximum 9999)"
$location = "eastus"  # Or your preferred region

# 2. Create resource group
az group create \\
  --name $resourceGroup \\
  --location $location

# 3. Set environment variables
$env:RESOURCE_GROUP = $resourceGroup
$env:LOCATION = $location

Write-Host "✅ Resource group created: $resourceGroup"
```

### Phase 2: Azure Resource Deployment

Each Azure service will be deployed using Azure CLI commands with proper:
- Naming conventions
- SKU sizing appropriate for POC
- Networking and security configuration
- Cost optimization settings

See the Lab Steps section below for specific deployment commands.

### Phase 3: Configuration & Validation

All deployed resources will be validated to ensure:
- Proper connectivity between services
- Correct authentication and access
- Expected data flows and outputs
"""
    
    def _generate_lab_steps_template(self) -> str:
        """Generate template for lab steps section."""
        return """## Lab Steps

### Step 1: Deploy Primary Resource
**Objective**: Deploy the main Azure resource for this POC

```azure-cli
az <resource-type> create \\
  --resource-group $resourceGroup \\
  --name <resource-name> \\
  --location $location \\
  [additional parameters]
```

**Validation**:
```azure-cli
az <resource-type> show \\
  --resource-group $resourceGroup \\
  --name <resource-name>
```

**Expected Output**: Resource shown as "Succeeded" status

---

### Step 2: Configure Resource
**Objective**: Configure the resource with POC-specific settings

[Configuration commands here]

---

### Step 3: Deploy Secondary Resources
**Objective**: Deploy supporting Azure services

[Deployment commands for dependent services]

---

### Step 4: Establish Connectivity
**Objective**: Verify communication between services

[Networking validation commands]

---

### Step 5: Validate End-to-End Functionality
**Objective**: Test the complete POC scenario

[Functional validation tests]

---

### Step 6: Review Results & Costs
**Objective**: Analyze POC results and cost implications

```azure-cli
# Review resource usage
az monitor metrics list \\
  --resource-group $resourceGroup \\
  --resource-type "Microsoft.*/[resource-name]" \\
  --interval PT1H

# Estimate costs
az costmanagement export create \\
  --name "poc-cost-analysis" \\
  --resource-group $resourceGroup
```

**Review Points**:
- [ ] Resource utilization metrics
- [ ] Cost estimates for 30/90-day periods
- [ ] Performance metrics achieved vs. targets
- [ ] Scaling recommendations

---
"""
    
    def _generate_troubleshooting_section(self) -> str:
        """Generate troubleshooting section."""
        return """## Troubleshooting

### Common Issues & Solutions

#### Issue: Authentication Failed
**Error**: `AuthenticationError` or `Unauthorized`

**Solution**:
1. Verify Azure CLI credentials: `az account show`
2. Ensure service principal has required roles: `az role assignment list --assignee <id>`
3. Check API keys are correctly set in environment variables
4. Verify resource access policies

#### Issue: Resource Deployment Timeout
**Error**: `ResourceDeploymentTimeout` or `InternalServerError`

**Solution**:
1. Check resource quota: `az vm list-usage --location <region>`
2. Try deployment in different region
3. Verify service availability in region
4. Check subscription limits

#### Issue: Connectivity Issues
**Error**: `ConnectionTimeout` or `NetworkUnreachable`

**Solution**:
1. Verify network security groups (NSG) rules
2. Check firewall rules and exceptions
3. Validate subnet configuration
4. Review service endpoint configuration

### Cleanup Script

```powershell
# Remove all POC resources
az group delete \\
  --name $resourceGroup \\
  --yes \\
  --no-wait

Write-Host "✅ Resource group deletion initiated"
```

### Getting Help

- **Azure Support**: [portal.azure.com](https://portal.azure.com)
- **Microsoft Docs**: [learn.microsoft.com](https://learn.microsoft.com)
- **Azure CLI Reference**: `az --help`
"""
    
    def _generate_next_steps(self, solution_area: str) -> str:
        """Generate next steps section."""
        return f"""## Next Steps & Recommendations

### Post-POC Activities

1. **Review Results**
   - [ ] Performance meets requirements
   - [ ] Cost is acceptable
   - [ ] Architecture aligns with business needs

2. **Design Production Deployment**
   - High availability and disaster recovery
   - Enhanced security and compliance
   - Monitoring, alerting, and automation

3. **Develop Training Plan**
   - Operations team training
   - Developer onboarding
   - Documentation updates

4. **Plan Migration Strategy** (if applicable)
   - Phased rollout approach
   - Rollback procedures
   - Data migration plan

### Related Azure Resources

- Microsoft Architecture Center: [azure.microsoft.com/architectures](https://azure.microsoft.com/architectures)
- Well-Architected Framework: [learn.microsoft.com/azure/well-architected](https://learn.microsoft.com/azure/well-architected)
- Cost Management + Billing: [portal.azure.com](https://portal.azure.com)
- Azure Advisor: Get optimization recommendations

---

**Last Updated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
    
    def generate_poc(self, solution_area: str, scenario: str, 
                    services: List[str], description: str = "") -> POCDocument:
        """
        Generate a complete POC document.
        
        Args:
            solution_area: Name of solution area
            scenario: POC scenario description
            services: List of Azure services to use
            description: Additional description
            
        Returns:
            POCDocument with generated content
        """
        
        # Build the markdown content
        content = f"""# Proof of Concept: {scenario}

**Solution Area**: {solution_area}  
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Status**: Ready for Lab Implementation

---

{self._generate_executive_summary(solution_area, scenario, services)}

---

{self._generate_architecture_section(services)}

---

{self._generate_prerequisites_section(services)}

---

{self._generate_deployment_section(solution_area)}

---

{self._generate_lab_steps_template()}

---

{self._generate_troubleshooting_section()}

---

{self._generate_next_steps(solution_area)}
"""
        
        return POCDocument(
            title=scenario,
            solution_area=solution_area,
            generated_date=datetime.now().isoformat(),
            content=content,
            metadata={
                "services": services,
                "status": "generated",
                "version": "1.0"
            }
        )
    
    def save_poc(self, poc: POCDocument, output_dir: str = "pocs") -> str:
        """
        Save POC document to file.
        
        Args:
            poc: POC document to save
            output_dir: Output directory
            
        Returns:
            Path to saved file
        """
        import os
        
        os.makedirs(output_dir, exist_ok=True)
        
        # Create filename from scenario
        filename = poc.title.lower().replace(" ", "_").replace("/", "-")
        filepath = os.path.join(output_dir, f"{filename}.md")
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(poc.content)
        
        print(f"✅ POC saved to {filepath}")
        return filepath


def create_sample_pocs() -> List[POCDocument]:
    """Create sample POCs for demonstration."""
    
    generator = POCGenerator()
    
    pocs = [
        generator.generate_poc(
            solution_area="Cloud Infrastructure",
            scenario="Containerize Legacy ASP.NET Application",
            services=[
                "Azure Container Registry",
                "Azure Kubernetes Service (AKS)",
                "Azure SQL Database",
                "Azure Application Insights",
                "Azure Virtual Network"
            ],
            description="Migrate and containerize legacy .NET application to AKS"
        ),
        generator.generate_poc(
            solution_area="Data & Analytics",
            scenario="Real-Time IoT Analytics Pipeline",
            services=[
                "Azure Event Hubs",
                "Azure Stream Analytics",
                "Azure Data Lake Storage",
                "Azure Synapse Analytics",
                "Power BI"
            ],
            description="Build real-time IoT data processing and analytics"
        ),
        generator.generate_poc(
            solution_area="AI & Machine Learning",
            scenario="Build RAG-Powered Knowledge Assistant",
            services=[
                "Azure OpenAI Service",
                "Azure AI Search",
                "Azure App Service",
                "Azure Cosmos DB",
                "Azure Key Vault"
            ],
            description="Create a retrieval-augmented generation copilot"
        ),
    ]
    
    return pocs


if __name__ == "__main__":
    # Example usage
    pocs = create_sample_pocs()
    
    generator = POCGenerator()
    for poc in pocs:
        output_path = generator.save_poc(poc)
        print(f"✅ Generated: {output_path}")
