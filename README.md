# 🚀 Modern Data Platform (MDS)

Este repositório apresenta uma arquitetura de **Modern Data Stack** completa, projetada para escalabilidade, confiabilidade e observabilidade. O projeto demonstra a integração de ferramentas líderes de mercado para resolver problemas complexos de Engenharia de Dados.

## 🏗️ Arquitetura do Sistema

O pipeline segue os princípios de **DataOps** e **Infraestrutura como Código (IaC)**:

1.  **Infraestrutura**: Provisionada via **Terraform** (AWS S3, IAM, Glue).
2.  **Ingestão**: Scripts Python modulares com tratamento de erros e logs.
3.  **Qualidade de Dados**: Validação rigorosa com **Great Expectations** e **Pytest** antes da transformação.
4.  **Transformação**: **dbt (Data Build Tool)** utilizando modelagem dimensional (Star Schema) e testes automatizados.
5.  **Orquestração**: **Apache Airflow** gerenciando as dependências e o ciclo de vida dos dados.
6.  **CI/CD**: **GitHub Actions** automatizando o linting, testes unitários e deploys.

## 🛠️ Tecnologias Utilizadas

| Categoria | Ferramenta | Descrição |
| :--- | :--- | :--- |
| **IaC** | Terraform | Gestão de infraestrutura em nuvem |
| **Orquestração** | Apache Airflow | Agendamento e monitoramento de workflows |
| **Transformação** | dbt | SQL modular com controle de versão e testes |
| **Linguagem** | Python 3.11 | Ingestão e scripts de suporte |
| **Qualidade** | Great Expectations | Data profiling e validação de schema |
| **CI/CD** | GitHub Actions | Automação de testes e integração contínua |

## 📂 Estrutura do Projeto

- `/terraform`: Definições de infraestrutura AWS.
- `/dbt_project`: Modelos de dados, macros e testes dbt.
- `/orchestrator`: DAGs do Airflow para controle do pipeline.
- `/scripts`: Lógica de ingestão e processamento inicial.
- `/tests`: Suíte de testes de qualidade e integração.
- `/.github/workflows`: Configurações de automação CI/CD.

## 🚀 Como Executar

### Pré-requisitos
- Python 3.9+
- Terraform
- Docker (para rodar o Airflow localmente)

### Passo a Passo
1. **Provisionar Infra**:
   ```bash
   cd terraform
   terraform init
   terraform plan
   ```
2. **Rodar Transformações**:
   ```bash
   cd dbt_project
   dbt deps
   dbt run
   dbt test
   ```

## 📈 Diferenciais Técnicos
- **Idempotência**: Todos os scripts de ingestão são projetados para serem executados múltiplas vezes sem duplicar dados.
- **Testabilidade**: Cobertura de testes tanto no nível de código (Python) quanto no nível de dados (dbt).
- **Documentação**: dbt docs gerados automaticamente para linhagem de dados.

---
Desenvolvido por **Bruno Almeida** - *Engenheiro de Dados*
