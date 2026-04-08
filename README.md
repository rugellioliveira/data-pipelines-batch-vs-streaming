# 📊 Data Pipelines: Batch vs Streaming (Kafka)

Projeto demonstrando, na prática, a diferença entre processamento **Batch** e **Streaming** utilizando Python e Kafka.

---

## 🚀 Objetivo

Este projeto tem como objetivo apresentar:

* Diferença entre processamento batch e streaming
* Geração de eventos contínuos (streaming)
* Consumo em tempo real
* Estrutura básica de um pipeline de dados

---

## 🛠️ Tecnologias utilizadas

* Python
* Kafka (Docker)
* Zookeeper
* Biblioteca `confluent-kafka`

---

## 📁 Estrutura do projeto

```
data-pipelines-batch-vs-streaming/
│
├── batch/                # Processamento em lote (simulação)
│   ├── pipeline.ipynb    # Executar simulação
│   ├── vendas_raw.csv    # Dados para a simulação
|   └── README.md
├── streaming/
│   ├── producer.py       # Gera eventos
│   ├── consumer.py       # Consome eventos
│   └── README.md
│
├── docker-compose.yml    # Infraestrutura Kafka
├── requirements.txt
├── consumer.png
├── producer.png
├── .gitignore
└── README.md
```

---

## ⚙️ Como executar

### 1. Clonar o repositório

```
git clone https://github.com/seu-usuario/seu-repo.git
cd data-pipelines-batch-vs-streaming
```

---

### 2. Criar e ativar ambiente virtual

#### Windows (VS Code / PowerShell)

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

#### Ou via CMD

```
.venv\Scripts\activate.bat
```

---

### 3. Instalar dependências

```
pip install -r requirements.txt
```

---

### 4. Subir o Kafka com Docker

```
docker compose up -d
```

Verificar se está rodando:

```
docker compose ps
```

---

### 5. Rodar o Consumer

```
python streaming/consumer.py
```

---

### 6. Rodar o Producer

```
python streaming/producer.py
```

---

## 🔄 Como funciona

### 📌 Streaming

* O **producer** gera eventos simulando vendas
* Os eventos são enviados para um tópico Kafka (`vendas`)
* O **consumer** lê os eventos em tempo real

Exemplo de evento:

-> producer
![producer](producer.png)

-> consumer
![consumer](consumer.png)

---

### 📌 Batch

* Processamento em lote (arquivos ou dados acumulados)
* Executado sob demanda (não contínuo)

---

## 🧠 Conceitos demonstrados

| Conceito    | Descrição              |
| ----------- | ---------------------- |
| Batch       | Processamento em lote  |
| Streaming   | Processamento contínuo |
| Producer    | Envia eventos          |
| Consumer    | Consome eventos        |
| Kafka Topic | Canal de mensagens     |

---

## 📌 Observações

* Projeto com foco educacional
* Simulação de eventos (não dados reais)

---

## 📄 Licença

Projeto educacional.