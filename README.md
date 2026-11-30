# Agenda de Contatos

Projeto Final da disciplina de Lógica da Programação — Tema 5: Agenda de Contatos.

Sistema em Python, executado no terminal, que permite cadastrar, buscar, listar, editar e excluir contatos. Os dados são armazenados em um arquivo TXT, permitindo que os contatos sejam recuperados ao iniciar o programa novamente

---

## Como executar o programa

### Requisitos
- Python 3 instalado (https://www.python.org/downloads/)
- Nenhuma biblioteca externa é necessária: o programa usa apenas módulos que já vêm com o Python (incluindo o módulo `datetime`.)

### Passo a passo
1. Abra a pasta principal do projeto no VS Code.
2. Abra o terminal integrado em Terminal > Novo Terminal
3. Certifique-se de que o terminal está na pasta principal agenda-de-contatos.
4. Execute o comando:
   ```
   python -m agenda_contatos.main
   ```
5. Utilize o menu digitando o número da opção desejada e pressionando Enter.
   
  No Windows, caso o comando python não funcione, verifique a instalação do Python. Em alguns ambientes,    também é possível utilizar `py -m agenda_contatos.main`.
 
   Os contatos são armazenados no arquivo `contatos.txt`, localizado na pasta principal do projeto. O programa carrega os contatos automaticamente ao iniciar e salva as alterações após cada cadastro, edição ou exclusão.


---

## Funcionalidades implementadas

### Menu principal
```
1 - Cadastrar contato
2 - Buscar contato por nome
3 - Listar todos os contatos
4 - Editar contato
5 - Excluir contato
0 - Sair
```

### 1. Cadastro de contatos
- Cadastro com **nome, telefone, e-mail e endereço**
- Campos opcionais: **apelido, data de nascimento e observações** (basta apertar Enter para pular)
- **Nome e telefone são obrigatórios**: o programa repete a pergunta até serem preenchidos
- **Validação do telefone:** aceita apenas números e os símbolos `( ) -`, com DDD, totalizando 10 ou 11 dígitos. Exemplo: `(81) 99999-1234`
- **Validação do e-mail** (quando informado): exige um único `@`, sem espaços, e um domínio válido. Exemplo: `nome@dominio.com`
- **Validação da data de nascimento** (quando informada): aceita os formatos `DD/MM/AAAA`, `DD-MM-AAAA` e `DDMMAAAA`, e sempre guarda no formato `DD/MM/AAAA`. Datas inexistentes (como 31/02), futuras ou anteriores a 1900 são recusadas
- **Verificação de contato já cadastrado:** não permite repetir o mesmo nome nem o mesmo telefone (o telefone é comparado apenas pelos números, então `(81) 99999-1234` e `81999991234` são considerados iguais)

### 2. Busca e listagem
- **Busca por nome:** aceita parte do nome e não diferencia maiúsculas de minúsculas. Mostra todos os dados de cada contato encontrado
- **Listagem:** exibe todos os dados de todos os contatos cadastrados
- Quando existem vários resultados, eles são apresentados em uma lista numerada.
- Mensagens informativas quando nenhum contato é encontrado ou quando a agenda está vazia

### 3. Edição e exclusão
- **Localização do contato pelo nome:** se houver mais de um resultado, o usuário escolhe pelo número (ou digita 0 para cancelar)
- **Edição** de todos os campos, com as mesmas validações do cadastro:
  - `Enter` mantém o valor atual
  - `-` apaga um campo opcional
  - não permite que o nome ou o telefone fiquem iguais aos de outro contato
  - as alterações só são aplicadas depois que todos os campos foram preenchidos com sucesso
- **Exclusão** com **confirmação**: o contato só é removido se o usuário responder `s`; qualquer outra resposta cancela

### 4. Armazenamento de dados
- Dados salvos no arquivo **`contatos.txt`**
- Carregamento automático dos contatos ao iniciar o programa
- Salvamento automático após cada cadastro, edição ou exclusão
- Utilização de `open(), with` e operações de leitura e escrita em arquivos
- Caso o arquivo ainda não exista, o programa inicia com uma lista vazia de contatos.

---

## Conceitos de programação utilizados

| Conceito | Onde aparece |
|---|---|
| Variáveis e constantes | Dados dos contatos, nome do arquivo de dados |
| Operadores | Comparações e operadores lógicos (`and`, `or`, `not`, `in`) nas validações |
| Estruturas condicionais (`if`, `elif`, `else`) | Menu, validações, confirmações |
| Estruturas de repetição (`while`, `for`) | Menu principal, leitura com validação, busca e listagem |
| Listas | Lista principal de contatos, com `append()` para adicionar e `del` para remover |
| Dicionários | Cada contato é um dicionário (nome, telefone, e-mail, endereço, apelido, nascimento, observações) |
| Funções | Todo o programa é dividido em funções |
| Manipulação de arquivos | `open(), with, read()` e `write()`, leitura e escrita em arquivo TXT |
| Tratamento de erros | `try`/`except` no carregamento do arquivo e na validação de datas |

---

## Integrantes do grupo e divisão de tarefas

> **Preencham os nomes de cada integrante.**

### Integrante 1 — Sara Laís
**Responsabilidade: Cadastro de contatos**
- Criou a função `cadastrar_contato()`, que solicita nome, telefone, e-mail, endereço, apelido, data de nascimento e observações com `input()`
- Organizou os dados de cada contato em um dicionário e adicionou à lista principal com `append()`
- Implementou a validação dos campos obrigatórios e as funções de validação: `telefone_valido()`, `email_valido()`, `data_valida()` e `buscar_duplicado()`
- Criou as funções de leitura com repetição até a resposta ser válida: `ler_texto()`, `ler_telefone()`, `ler_email()` e `ler_data()`

### Integrante 2 — Matheus Ruan
**Responsabilidade: Busca e listagem**
- Criou a função `buscar_contato()`, que pesquisa contatos pelo nome (usando `.lower()` para ignorar maiúsculas e minúsculas)
- Criou a função `listar_contatos()`, que exibe todos os dados de cada contato
- Implementou as mensagens para quando nenhum resultado é encontrado ou a agenda está vazia

### Integrante 3 — Arthur Victor
**Responsabilidade: Edição e exclusão**
- Criou a função `escolher_contato()`, que localiza um contato pelo nome e permite escolher entre vários resultados
- Criou a função `editar_contato()`, que permite alterar nome, telefone, e-mail, endereço e os campos opcionais, mantendo as validações
- Criou a função `excluir_contato()`, com confirmação do usuário antes de remover o contato da lista

### Integrante 4 — Evelyn Orico
**Responsabilidade: Arquivos e integração**
- Desenvolveu o arquivo `arquivos.py`.
- Implementou as funções `salvar_contatos()` e `carregar_contatos()` para persistência dos dados em arquivo TXT.
- Criou o menu principal do programa, no arquivo `main.py`.
- Integrou as funções dos outros integrantes em um único programa
- Organizou a estrutura do projeto em módulos Python.
- Realizou os testes do funcionamento completo do sistema
