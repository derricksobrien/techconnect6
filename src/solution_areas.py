"""
Microsoft Solution Areas for POC Generation

Defines the 3 main solution areas and their related Azure services,
architecture patterns, and common use cases.
"""

SOLUTION_AREAS = {
    "cloud_infrastructure": {
        "name": "Cloud Infrastructure & Modernization",
        "description": "Build, migrate, and modernize applications on Azure",
        "icon": "🏗️",
        "azure_services": [
            "Azure Virtual Machines",
            "Azure App Service",
            "Azure Container Instances (ACI)",
            "Azure Kubernetes Service (AKS)",
            "Azure Database for PostgreSQL",
            "Azure Database for MySQL",
            "Azure SQL Database",
            "Azure Storage",
            "Azure Virtual Networks",
            "Azure Load Balancer"
        ],
        "architecture_patterns": [
            "Lift-and-shift migration",
            "Strangler fig pattern",
            "Microservices architecture",
            "Containerized applications",
            "Hybrid cloud deployment"
        ],
        "use_cases": [
            "Migrate on-premises workloads to Azure",
            "Containerize legacy applications",
            "Build scalable web applications",
            "Multi-tier application architecture",
            "Database migration and optimization"
        ],
        "github_keywords": [
            "azure app service",
            "aks kubernetes",
            "azure migration",
            "azure infrastructure",
            "azure terraform",
            "azure bicep"
        ],
        "microsoft_docs": [
            "https://learn.microsoft.com/en-us/azure/architecture/browse/",
            "https://learn.microsoft.com/en-us/azure/app-service/",
            "https://learn.microsoft.com/en-us/azure/aks/"
        ]
    },
    
    "data_analytics": {
        "name": "Data & Analytics",
        "description": "Extract insights from data with scalable analytics solutions",
        "icon": "📊",
        "azure_services": [
            "Azure Synapse Analytics",
            "Azure Data Factory",
            "Azure Stream Analytics",
            "Azure Event Hubs",
            "Azure Cosmos DB",
            "Azure Data Lake Storage",
            "Power BI",
            "Azure Databricks",
            "Azure Data Explorer",
            "Azure Analysis Services"
        ],
        "architecture_patterns": [
            "Data lake architecture",
            "Data warehouse pattern",
            "Real-time streaming pipeline",
            "Batch processing pipeline",
            "Lambda architecture (batch + real-time)",
            "ELT (Extract, Load, Transform)"
        ],
        "use_cases": [
            "Real-time analytics dashboards",
            "Data warehouse consolidation",
            "IoT data processing",
            "Business intelligence solutions",
            "Data migration from on-premises"
        ],
        "github_keywords": [
            "azure synapse",
            "azure data factory",
            "stream analytics",
            "event hubs",
            "databricks",
            "data lake"
        ],
        "microsoft_docs": [
            "https://learn.microsoft.com/en-us/azure/synapse-analytics/",
            "https://learn.microsoft.com/en-us/azure/data-factory/",
            "https://learn.microsoft.com/en-us/azure/stream-analytics/"
        ]
    },
    
    "ai_ml": {
        "name": "AI & Machine Learning",
        "description": "Build intelligent applications with AI and machine learning",
        "icon": "🤖",
        "azure_services": [
            "Azure OpenAI Service",
            "Azure Machine Learning",
            "Azure Cognitive Services",
            "Azure AI Language",
            "Azure AI Vision",
            "Azure AI Document Intelligence",
            "Azure Bot Service",
            "Azure AI Search",
            "Azure Databricks",
            "Azure Applied AI Services"
        ],
        "architecture_patterns": [
            "Retrieval-Augmented Generation (RAG)",
            "Fine-tuning and prompt engineering",
            "ML model training pipeline",
            "Batch inference pipeline",
            "Real-time scoring",
            "Generative AI with grounding"
        ],
        "use_cases": [
            "Build copilots with your data (RAG)",
            "Document classification and extraction",
            "Sentiment analysis and NLP",
            "Computer vision applications",
            "Anomaly detection",
            "Chatbots and conversational AI"
        ],
        "github_keywords": [
            "azure openai",
            "azure machine learning",
            "rag retrieval augmented",
            "cognitive services",
            "langchain",
            "semantic kernel",
            "llm"
        ],
        "microsoft_docs": [
            "https://learn.microsoft.com/en-us/azure/ai-services/",
            "https://learn.microsoft.com/en-us/azure/machine-learning/",
            "https://learn.microsoft.com/en-us/azure/ai-services/openai/"
        ]
    }
}

def get_solution_area(key: str) -> dict:
    """Get solution area by key."""
    return SOLUTION_AREAS.get(key)

def list_solution_areas() -> list:
    """List all solution areas."""
    return list(SOLUTION_AREAS.keys())

def get_solution_area_names() -> dict:
    """Get all solution area names and descriptions."""
    return {key: {"name": area["name"], "description": area["description"]} 
            for key, area in SOLUTION_AREAS.items()}
