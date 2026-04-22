# 🏋️ Sistema de Agendamento da Academia – CondoTraining

Projeto desenvolvido em **Python** com o objetivo de gerenciar o agendamento de horários da academia de um condomínio, respeitando regras de disponibilidade e controle de usuários por período.

Este sistema foi criado como prática acadêmica no curso de **Desenvolvimento de Sistemas – ETEC**, aplicando conceitos de lógica de programação, estruturas de dados e regras de negócio.

---

## 🎯 Objetivo do Projeto

O sistema tem como objetivo:
- Permitir o **agendamento de horários** na academia do condomínio
- Controlar o **número máximo de usuários por horário**
- Evitar **conflitos de agendamento**
- Listar todos os agendamentos realizados de forma clara

---

## ⚙️ Funcionalidades

- ✅ Criar novo agendamento
- ✅ Definir data e horário do treino
- ✅ Limitar a **3 usuários por horário**
- ✅ Listar todos os agendamentos realizados
- ✅ Controle de horários disponíveis por dia
- ✅ Interface simples via terminal (console)

---

## 🧠 Regras de Negócio

- Cada horário tem duração de **1 hora**
- Cada horário permite no máximo **3 usuários**
- Um usuário fornece:
  - Nome
  - CPF
  - Apartamento
  - Bloco
  - Data
  - Horário
- O sistema impede agendamento em horários lotados

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- Visual Studio Code
- Git e GitHub

---

## ▶️ Como Executar o Projeto

1. Clone o repositório:
   ```bash
   git clone https://github.com/tjaquino-dev/agendamento_academia.git
  
