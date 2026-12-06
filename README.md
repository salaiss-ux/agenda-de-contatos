# Agenda de Contatos

Projeto Final da disciplina de Lógica da Programação — IFPE.

**Tema 5: Agenda de Contatos**

Sistema desenvolvido em Python e executado pelo terminal, que permite cadastrar, buscar, listar, editar e excluir contatos. Os dados são armazenados em um arquivo TXT, permitindo que os contatos sejam recuperados ao iniciar o programa novamente.

---

## Como executar o programa

### Requisitos

- Python 3 instalado ([https://www.python.org/downloads/](https://www.python.org/downloads/)).
- Nenhuma biblioteca externa é necessária: o programa utiliza recursos nativos do Python, incluindo o módulo `datetime`.

### Organização dos arquivos

O projeto está organizado da seguinte forma:

```text
agenda-de-contatos/
│
├── agenda_contatos/
│   ├── __init__.py
│   ├── arquivos.py
│   ├── busca.py
│   ├── cadastro.py
│   ├── gerenciamento.py
│   └── main.py
│
├── contatos.txt
└── README.md
```

### Passo a passo

1. Abra a pasta principal do projeto no VS Code.
2. Abra o terminal integrado em **Terminal > Novo Terminal**.
3. Certifique-se de que o terminal está na pasta principal `agenda-de-contatos`.
4. Execute o comando:

```bash
python -m agenda_contatos.main
```

- No Windows, caso o comando `python` não funcione, verifique a instalação do Python. Também é possível tentar `py -m agenda_contatos.main`.
- No Linux/Mac, se necessário, use `python3 -m agenda_contatos.main`.

5. Use o menu digitando o número da opção desejada e pressionando Enter.

> Os contatos ficam salvos em `contatos.txt`, na pasta principal do projeto. Ao abrir o programa novamente, os contatos cadastrados anteriormente são carregados automaticamente.

---

## Funcionalidades implementadas

### Menu principal

```text
1 - Cadastrar contato
2 - Buscar contato
3 - Listar contatos
4 - Editar contato
5 - Excluir contato
0 - Sair
```

### 1. Cadastro de contatos

- Cadastro com **nome, telefone, e-mail e endereço**.
- Campos opcionais: **apelido, data de nascimento e observações** (basta apertar Enter para pular).
- **Nome e telefone são obrigatórios**: o programa repete a pergunta até serem preenchidos.
- **Validação do telefone:** aceita números e os símbolos `( ) -` e espaço, com DDD, totalizando 10 ou 11 dígitos. Exemplo: `(81) 99999-1234`.
- **Validação do e-mail** (quando informado): exige um único `@`, sem espaços, e um domínio com extensão. Exemplo: `nome@dominio.com`.
- **Validação da data de nascimento** (quando informada): aceita o formato `DD/MM/AAAA`. Datas inexistentes, futuras ou anteriores a 1900 são recusadas.
- **Verificação de contato já cadastrado:** não permite repetir o mesmo nome nem o mesmo telefone (o telefone é comparado apenas pelos números, então `(81) 99999-1234` e `81999991234` são considerados iguais).

### 2. Busca e listagem

- **Busca por nome:** aceita parte do nome e não diferencia maiúsculas de minúsculas.
- Quando mais de um contato é encontrado, o programa apresenta os resultados numerados para o usuário escolher qual deseja visualizar.
- **Listagem:** exibe todos os dados de todos os contatos cadastrados.
- Mensagens informativas quando nenhum contato é encontrado ou quando a agenda está vazia.

### 3. Edição e exclusão

- **Localização do contato pelo nome:** permite localizar um contato pelo nome; se houver mais de um resultado, o usuário escolhe pelo número (ou digita 0 para cancelar).
- **Edição** de todos os campos, com as mesmas validações do cadastro:
  - `Enter` mantém o valor atual.
  - `-` apaga um campo opcional.
  - Não permite que o nome ou o telefone fiquem iguais aos de outro contato.
- **Exclusão** com **confirmação**: o contato só é removido se o usuário responder `s`; qualquer outra resposta cancela a exclusão.

### 4. Armazenamento de dados

- Os dados são armazenados no arquivo `contatos.txt`.
- A persistência utiliza manipulação de arquivos com `open()` e `with`.
- Os dados de cada contato são gravados em uma linha, com os campos separados por ponto e vírgula.
- A função `carregar_contatos()` recupera os registros ao iniciar o programa.
- A função `salvar_contatos()` atualiza o arquivo após cadastro, edição ou exclusão.
- Caso o arquivo ainda não exista, o programa inicia com uma lista vazia de contatos.

---

## Conceitos de programação utilizados

| Conceito | Onde aparece |
|---|---|
| Variáveis e constantes | Dados dos contatos e lista de campos |
| Operadores | Comparações e operadores lógicos (`and`, `or`, `not`, `in`) nas validações |
| Estruturas condicionais (`if`, `elif`, `else`) | Menu, validações e confirmações |
| Estruturas de repetição (`while`, `for`) | Menu principal, leitura dos campos com validação, busca e listagem |
| Listas | Lista principal de contatos, com `append()` para adicionar e `del` para remover |
| Dicionários | Organização dos dados de cada contato (nome, telefone, e-mail, endereço, apelido, nascimento e observações) |
| Funções | Divisão do programa em funções específicas para cada funcionalidade |
| Manipulação de arquivos | `open()`, `with` e operações de leitura e escrita em arquivo TXT |
| Tratamento de erros | `try` e `except` no carregamento do arquivo e na validação de datas |
| Importação de módulos | Integração entre os arquivos do pacote `agenda_contatos` |

---

## Integrantes do grupo e responsabilidades

| Integrante | Arquivos e responsabilidades |
|---|---|
| **Sara Laís** | `cadastro.py` — Cadastro de contatos e validação dos dados |
| **Matheus Ruan** | `busca.py` — Busca e listagem de contatos |
| **Arthur Victor** | `gerenciamento.py` — Edição e exclusão de contatos |
| **Evellyn Orico** | `arquivos.py` e `main.py` — Armazenamento dos dados, menu principal e integração do programa |

### Integrante 1 — Sara Laís

**Responsabilidade: Cadastro de contatos**

- Criou o arquivo `cadastro.py`.
- Criou a função `cadastrar_contato()`, que solicita nome, telefone, e-mail, endereço, apelido, data de nascimento e observações com `input()`.
- Organizou os dados de cada contato em um dicionário e adicionou à lista principal com `append()`.
- Implementou a validação dos campos obrigatórios e as funções de validação: `telefone_valido()`, `email_valido()`, `data_valida()` e `buscar_duplicado()`.
- Criou as funções de leitura com repetição até a resposta ser válida: `ler_texto()`, `ler_telefone()`, `ler_email()` e `ler_data()`.

### Integrante 2 — Matheus Ruan

**Responsabilidade: Busca e listagem**

- Criou o arquivo `busca.py`.
- Criou a função `buscar_contato()`, que pesquisa contatos pelo nome (usando `.lower()` para ignorar maiúsculas e minúsculas).
- Implementou a apresentação numerada dos contatos encontrados, permitindo escolher qual deseja visualizar.
- Criou a função `listar_contatos()`, que exibe todos os dados de cada contato.
- Implementou as mensagens para quando nenhum contato é encontrado ou quando a agenda está vazia.

### Integrante 3 — Arthur Victor

**Responsabilidade: Edição e exclusão**

- Criou o arquivo `gerenciamento.py`.
- Criou a função `escolher_contato()`, que localiza um contato pelo nome e permite escolher entre vários resultados.
- Criou a função `editar_contato()`, que permite alterar nome, telefone, e-mail, endereço e os campos opcionais, mantendo as validações.
- Criou a função `excluir_contato()`, com confirmação do usuário antes de remover o contato da lista.

### Integrante 4 — Evellyn Orico

**Responsabilidade: Arquivos e integração**

- Criou o arquivo `arquivos.py`.
- Desenvolveu as funções `salvar_contatos()` e `carregar_contatos()` usando `open()`, `with` e operações de escrita e leitura em arquivos TXT.
- Criou o arquivo `main.py` e desenvolveu o menu principal do programa, com estrutura de repetição.
- Integrou as funções dos outros integrantes em um único programa.
- Organizou a estrutura do projeto em módulos Python.
- Realizou os testes de cadastro, busca, listagem, edição, exclusão e persistência dos contatos.

---

## Considerações finais

O projeto foi desenvolvido com o objetivo de aplicar os conceitos estudados na disciplina de Lógica da Programação, utilizando Python para construir um sistema simples de gerenciamento de contatos.

A divisão do programa em módulos permite organizar melhor as funcionalidades e facilita a manutenção e a integração do código.

---
