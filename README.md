# API REST Python

API REST desenvolvida em Flask para gerenciamento de alunos, templates de mensagens e registro de mensagens enviadas. O envio de mensagens é integrado a um webhook do n8n.

## Requisitos

- Python 3.10 ou superior
- MySQL 8 ou compatível
- Git (opcional, para clonar o repositório)
- Acesso ao webhook do n8n caso seja necessário testar o envio real de mensagens

## Instalação

Clone o projeto e entre na pasta:

```bash
git clone <URL_DO_REPOSITORIO>
cd api-rest-python
```

Crie e ative um ambiente virtual:

### Windows (PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Configuração do banco de dados

Crie um banco MySQL e disponibilize as tabelas utilizadas pela API:

- `base_student`
- `base_messagetemplate`
- `base_sendmessage`

As colunas usadas pela aplicação são:

- `base_student`: `id`, `name`, `phonenumber`, `datestart`, `datedue`, `monthlyfee`, `waspaid`
- `base_messagetemplate`: `id`, `name`, `text`
- `base_sendmessage`: `id`, `studentid`, `templatemessageid`, `wasasucced`, `datecreated`

O projeto não possui um script de migração ou criação do schema. Portanto, use o dump/schema do ambiente original antes de iniciar a API.

## Variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto. Não versiona esse arquivo, pois ele pode conter senhas e URLs privadas.

```env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD= sua_senha
MYSQL_DATABASE=prome_db
N8N_WEBHOOK_URL=https://seu-host-n8n/webhook/seu-webhook
```

`N8N_WEBHOOK_URL` pode ficar vazio durante o desenvolvimento. Nesse caso, o envio será tratado como falha simulada e não chamará o n8n. Para o envio real, informe a URL correta do webhook.

## Executando a API

Com o ambiente virtual ativado, execute:

```bash
python app.py
```

A API ficará disponível em:

```text
http://localhost:5000
```

O modo debug do Flask está habilitado no arquivo `app.py`, portanto a aplicação será recarregada automaticamente durante o desenvolvimento.

## Endpoints disponíveis

### Alunos

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | `/students` | Lista os alunos |
| GET | `/students/<id>` | Busca um aluno |
| POST | `/students` | Cria um aluno |
| PUT | `/students/<id>` | Atualiza um aluno |
| DELETE | `/students/<id>` | Exclui um aluno |

Exemplo de criação:

```json
{
  "name": "Maria Silva",
  "phonenumber": "21912345678",
  "datestart": "2026-01-01",
  "datedue": 10,
  "monthlyfee": 150.00,
  "waspaid": false
}
```

### Templates

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | `/templates` | Lista os templates |
| GET | `/templates/<id>` | Busca um template |
| POST | `/templates` | Cria um template |
| PUT | `/templates/<id>` | Atualiza um template |
| DELETE | `/templates/<id>` | Exclui um template |

Exemplo de criação:

```json
{
  "name": "Lembrete de mensalidade",
  "text": "Olá, {{studentName}}. Sua mensalidade de {{monthlyFee}} vence em {{dueDate}}."
}
```

Os marcadores disponíveis nos templates são `{{studentName}}`, `{{monthlyFee}}` e `{{dueDate}}`.

### Envio de mensagens

| Método | Rota | Descrição |
| --- | --- | --- |
| POST | `/send-message/bulk` | Envia uma mensagem para vários alunos |
| GET | `/sent-messages` | Lista o histórico de envios |

Exemplo de envio em lote:

```json
{
  "templateId": 1,
  "studentsIds": [1, 2]
}
```

O telefone enviado ao n8n recebe o prefixo `55` automaticamente.

### Mock do n8n

Para testar a rota de mock sem chamar um serviço externo:

```text
GET http://localhost:5000/mock-n8n?telephone=5521912345678&message=Teste
```

## Testando com Postman

Importe os arquivos disponíveis na pasta `postman/` no Postman. Configure a URL base como `http://localhost:5000` e certifique-se de que o MySQL esteja em execução.

## Estrutura do projeto

```text
app.py                 Inicialização da aplicação Flask
routes/                Rotas HTTP
repositories/          Acesso aos dados no MySQL
validations/           Validação dos payloads
database/              Conexão com o banco
integrations/           Integração com o n8n
utils/                 Funções auxiliares
postman/               Recursos para testes no Postman
```

## Solução de problemas

- **Erro de conexão com o MySQL:** confirme se o serviço está ativo e se os valores de `MYSQL_*` no `.env` estão corretos.
- **Erro de tabela inexistente:** confirme se o schema do banco foi importado e se `MYSQL_DATABASE` aponta para o banco correto.
- **Envio ao n8n falhando:** verifique `N8N_WEBHOOK_URL`, a conectividade com o webhook e o formato esperado pelo workflow.
- **Dependências não encontradas:** confirme que o ambiente virtual está ativado e execute novamente `pip install -r requirements.txt`.
