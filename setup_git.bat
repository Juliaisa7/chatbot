@echo off
cd /d "c:\Users\Julia\OneDrive\Área de Trabalho\chat bot"
"C:\Program Files\Git\bin\git.exe" init
"C:\Program Files\Git\bin\git.exe" config --global user.name "Julia"
"C:\Program Files\Git\bin\git.exe" config --global user.email "julia@example.com"
"C:\Program Files\Git\bin\git.exe" add .
"C:\Program Files\Git\bin\git.exe" commit -m "Initial commit: Sistema de Chat Bot com Respostas Automáticas"
"C:\Program Files\Git\bin\git.exe" branch -M main
echo Repositório Git inicializado e commit feito!
echo Agora você precisa:
echo 1. Criar um repositório no GitHub chamado 'chat-bot'
echo 2. Executar: git remote add origin https://github.com/SEU_USERNAME/chat-bot.git
echo 3. Executar: git push -u origin main