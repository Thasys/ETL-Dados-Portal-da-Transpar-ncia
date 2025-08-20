# Projeto de Análise Financeira do IFS (TCC)

Este projeto utiliza Django e Docker para criar um ambiente de análise de dados de despesas do Instituto Federal de Sergipe.

## Pré-requisitos (Para Linux Ubuntu)

Antes de começar, certifique-se de que você tem o Git e o Docker instalados.

1.  **Instalar Git:**
    ```bash
    sudo apt update
    sudo apt install git
    ```

2.  **Instalar Docker e Docker Compose:**
    ```bash
    # Instalar Docker Engine
    sudo apt install docker.io -y
    sudo systemctl start docker
    sudo systemctl enable docker

    # Adicionar seu usuário ao grupo do Docker para não precisar usar 'sudo'
    sudo usermod -aG docker $USER
    # IMPORTANTE: Você precisa fazer logout e login novamente para que essa permissão tenha efeito!

    # Instalar Docker Compose
    sudo apt install docker-compose -y
    ```

## Instruções de Execução

Siga estes passos para rodar o projeto localmente.

**1. Clonar o Repositório:**
Abra seu terminal e clone este projeto.```bash
git clone https://github.com/seu-usuario/tcc-analise-financeira-ifs.git
cd tcc-analise-financeira-ifs