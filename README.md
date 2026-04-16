# Chat Bot Simples

Este é um sistema de chat simples com bot de respostas automáticas.

## Como executar

1. Instalar dependências:
   ```
   pip install flask pytest requests
   ```

2. Executar o backend:
   ```
   python backend/app.py
   ```

3. Abrir o frontend:
   - Abrir `frontend/index.html` no navegador

4. Executar testes:
   ```
   pytest tests/
   ```

## API

- POST /chat: Enviar mensagem
- GET /chat: Obter histórico

## Funcionalidades

- Respostas automáticas baseadas em palavras-chave
- Interface de chat simples
- Histórico salvo em JSON e LocalStorage
- Testes automatizados