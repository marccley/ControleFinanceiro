# Sistema de Controle Financeiro Avançado

Aplicativo desktop em Python para gestão financeira pessoal. Reúne uma interface CustomTkinter, banco de dados SQLite, reconciliação automática de saldos e sincronização com o Dropbox.

**Idioma:** [English](README.md) | Português

## Funcionalidades

- **Visão geral:** patrimônio combinado, contas bancárias ativas, edição dos dados e do status das contas, criação e exclusão de contas, gerenciamento de categorias e gráfico de distribuição dos saldos.
- **Movimentações:** registre entradas e saídas com categoria, conta, descrição, valor e data. Despesas podem ser divididas em parcelas mensais, com eventual diferença de arredondamento aplicada à última parcela. Também é possível repetir um lançamento mensalmente por 12 meses.
- **Transferências:** transfira valores entre duas contas diferentes. O sistema verifica se há saldo suficiente na origem e registra os dois lados da operação.
- **Extrato:** filtre movimentações por período e conta, consulte o saldo do período, edite ou exclua lançamentos e exporte os resultados filtrados em CSV ou PDF.
- **Lançamentos agendados:** movimentações futuras permanecem no extrato e passam a compor o saldo da conta quando a data é alcançada.
- **Banco de dados e backup no Dropbox:** o arquivo do banco é `database.db`, na pasta do aplicativo no Dropbox. Ao iniciar, o aplicativo baixa o arquivo e compara a data de revisão com a cópia local, mantendo a mais recente. Ao fechar o aplicativo, envia o banco local ao Dropbox.
- **Aparência:** o modo claro ou escuro acompanha o sistema operacional quando disponível.

## Requisitos

- Python 3
- Tkinter (no Debian/Ubuntu: `sudo apt install python3-tk`)
- Credenciais do Dropbox para um aplicativo com acesso à pasta do aplicativo

Instale as dependências usadas pelo aplicativo:

```bash
pip install customtkinter darkdetect dropbox matplotlib reportlab sqlmodel tkcalendar python-dotenv
```

## Configuração do Dropbox

O banco de dados fica no Dropbox em `/database.db` (na raiz da pasta do aplicativo do Dropbox). O aplicativo também mantém uma cópia de trabalho local e sincroniza os arquivos ao iniciar e ao fechar.

1. Crie ou selecione um aplicativo da API do Dropbox com acesso à pasta do aplicativo e configure as permissões no console de desenvolvedor do Dropbox.
2. Obtenha a chave do aplicativo, o segredo do aplicativo e o token de atualização OAuth. Gere ou gerencie o token no console de desenvolvedor do Dropbox; o aplicativo lê essas credenciais do arquivo de ambiente local.
3. Crie ou edite `src/.env` com estes valores:

   ```dotenv
   APP_KEY=sua_chave_do_aplicativo_dropbox
   APP_SECRET=seu_segredo_do_aplicativo_dropbox
   REFRESH_TOKEN=seu_token_de_atualizacao_dropbox
   ```

   Mantenha as credenciais reais em sigilo. Não as publique nem as envie ao repositório.
4. Antes de iniciar o aplicativo pela primeira vez, confirme que `database.db` existe na pasta do aplicativo no Dropbox. O programa baixa esse banco durante a inicialização.

## Executar

Na raiz do repositório, execute:

```bash
python main.py
```

O aplicativo sincroniza o banco antes de abrir a janela principal. Ao fechar a janela, um backup é enviado ao Dropbox; aguarde a janela de backup fechar para concluir o envio.

## Tecnologias

Python, CustomTkinter, SQLModel/SQLAlchemy, SQLite, SDK do Dropbox, Matplotlib, ReportLab e TkCalendar.
