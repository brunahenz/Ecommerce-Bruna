# Projeto Financeiro

Projeto desenvolvido durante a disciplina de Programação Orientada a Objetos, utilizando Python. A proposta é aplicar os conceitos estudados em cada módulo em um sistema financeiro, trabalhando com receitas, despesas, categorias, contas, orçamentos, estratégias e lançamentos.

# MÓDULO 2

### Perguntas

**No Fechamento, os lançamentos originais foram copiados ou referenciados? Por quê?**

Resposta: Foram referenciados (`self.lancamentos = lancamentos`). A classe Fechamento serve apenas para ler e somar os valores das movimentações, sem precisar criar outra lista de lançamentos.

**Conciliação virou uma classe própria ou um método de Fechamento? Por quê?**

Resposta: No meu projeto, a classe Conciliação foi substituída por Orçamento, que é independente de Fechamento. Enquanto Fechamento reúne os saldos gerais, Orçamento gerencia os limites por categoria.

**O que acontece quando não há lançamentos no período, ou quando a conciliação não bate?**

Resposta: Quando não há lançamentos, o sistema inicializa a lista vazia (`[]`) e os métodos de cálculo retornam `0.0`, sem travar nem gerar erros. No meu caso, quando o orçamento estoura o limite, a classe informa o estouro retornando `True` no método `estourou_limite()` e apresenta valores negativos em `valor_restante()`.

---

# MÓDULO 3

**As estratégias de rendimento, juros e correção monetária usam interfaces separadas ou a mesma interface?**

Eu escolhi deixar cada uma com sua própria interface, porque, apesar de todas serem usadas em cálculos financeiros, cada uma tem uma função diferente. O rendimento calcula quanto um valor pode render, os juros calculam o aumento de um valor ao longo do tempo e a correção monetária serve para atualizar valores.

Assim, fica mais fácil entender o código e adicionar novas regras sem misturar tudo em uma classe só.

**Onde a estratégia escolhida fica guardada?**

No caso do cupom, a estratégia de desconto fica guardada dentro da própria classe Cupom. Dessa forma, cada cupom tem sua regra de desconto e pode utilizá-la enquanto estiver dentro da validade.

Nas outras estratégias, criei classes separadas para cada tipo de cálculo. Assim, posso utilizar a regra necessária de acordo com a situação, sem precisar alterar as outras classes.

**Que nova regra eu conseguiria adicionar sem editar as classes que já existem?**

Eu poderia criar uma nova estratégia de juros, uma forma diferente de rendimento ou outro tipo de correção monetária. Para isso, seria necessário criar uma nova classe seguindo a interface correspondente, sem precisar modificar as estratégias que já estão funcionando.

### Adaptação para o projeto financeiro

Como os exemplos dos capítulos envolviam descontos, cupons e frete, precisei adaptar essas ideias para o meu projeto. O desconto representa um abatimento financeiro, o cupom funciona como um benefício com prazo de validade e o conceito de frete foi adaptado para o cálculo de taxas de operações financeiras.

A ideia foi aproveitar os conceitos estudados nos capítulos e aplicá-los ao projeto que eu já vinha desenvolvendo, em vez de criar um sistema de loja separado.

---

# MÓDULO 4

### Perguntas

**Em cada caso (leitor, importador, exportador), você usou Simple Factory ou Factory Method? O que te fez escolher?**

Usei Simple Factory para escolher leitores e importadores. Para os exportadores, usei Factory Method, pois a classe base define o fluxo e as subclasses criam os documentos de formas diferentes.

**Nos seus serviços, o que é injetado e o que ainda é criado internamente? Por quê?**

O serviço recebe as fábricas de leitores e importadores e o exportador pelo construtor. Dessa forma, não precisa criar essas dependências diretamente.

**Onde está sua raiz de composição? Que colaborador você conseguiria substituir hoje sem editar nenhum serviço?**

A raiz de composição reúne as dependências necessárias para a aplicação funcionar. Na implementação inicial, ficava em `ecommerce/aplicacao.py`, na função `montar_aplicacao()`. Na estrutura atual, essa responsabilidade foi integrada ao `ecommerce/composicao/container.py`.

Nos testes, consigo substituir os colaboradores por objetos falsos sem precisar alterar o serviço.

### Adaptação para o projeto financeiro

Os leitores trabalham com arquivos de lançamentos financeiros, como CSV e JSON. Os importadores foram adaptados para reconhecer formatos de registros de diferentes bancos. Já os exportadores geram relatórios financeiros em CSV e HTML.

---

# MÓDULO 5

### Organização do projeto

Neste módulo, organizei melhor a estrutura do projeto, separando as responsabilidades em diferentes partes.

- `ecommerce/dominio/`: contém as classes e regras principais do sistema financeiro.
- `ecommerce/dominio/repositorios/`: contém a interface que define as operações dos repositórios.
- `ecommerce/aplicacao/`: contém os casos de uso, como cadastrar, consultar, listar, atualizar e remover lançamentos.
- `ecommerce/infraestrutura/`: contém as implementações dos repositórios, utilizando memória e SQLite.
- `ecommerce/composicao/`: contém o Container, responsável por montar e conectar as dependências da aplicação.

**Por que separar o domínio, a aplicação e a infraestrutura?**

Separei essas partes para que cada uma tenha uma responsabilidade. O domínio concentra as regras financeiras, a aplicação organiza as operações do sistema e a infraestrutura cuida de como os dados são armazenados.

Assim, consigo mudar a forma de armazenamento sem precisar alterar as regras de negócio e os casos de uso.

**Qual é a função da interface de repositório?**

A interface define quais operações um repositório precisa oferecer, sem depender de uma implementação específica. Dessa forma, posso utilizar um repositório em memória ou um repositório SQLite mantendo os mesmos contratos.

**Onde acontece a injeção de dependências?**

A injeção acontece nos casos de uso, que recebem o repositório pelo construtor. O Container, localizado em `ecommerce/composicao/container.py`, escolhe a implementação e monta as dependências necessárias.

Também integrei nesse Container o serviço de importação do Módulo 4, reunindo as dependências dos dois módulos em um único ponto de composição.

### Testes

Criei testes automatizados com pytest para verificar as regras do sistema, os casos de uso, os repositórios em memória e SQLite, a arquitetura e as operações de importação e exportação.

---

# MÓDULO 6

### Eventos de domínio

Neste módulo, implementei eventos de domínio para que o sistema consiga comunicar fatos que aconteceram sem precisar colocar todas as reações dentro dos casos de uso.

O principal evento criado foi `LancamentoRegistrado`, localizado em `ecommerce/dominio/eventos.py`.

Ele representa o fato de que uma receita ou despesa foi registrada no sistema. O evento informa o identificador, a descrição, o valor, o tipo, a categoria e a data do lançamento.

Escolhi anunciar esse fato porque o registro de um lançamento pode gerar outras ações, como auditoria e verificação de orçamento.

**Os eventos carregam objetos ou identificadores?**

Escolhi carregar os dados necessários do lançamento, incluindo seu identificador, em vez de enviar o próprio objeto. Assim, o evento funciona como um registro dos dados do fato ocorrido e não depende de um objeto que pode sofrer alterações posteriormente.

### Barramento de eventos e handlers

Criei a interface `BarramentoEventos` em `ecommerce/aplicacao/barramento_eventos.py` e sua implementação em memória em `ecommerce/infraestrutura/barramento_em_memoria.py`.

O barramento permite inscrever handlers para determinados eventos e chamar esses handlers quando o evento é publicado.

Também criei dois handlers:

- `AuditarLancamento`: registra uma mensagem de auditoria quando um lançamento é cadastrado.
- `NotificarOrcamento`: verifica se uma despesa registrada ultrapassou o limite do orçamento da sua categoria e gera uma notificação.

Dessa forma, o caso de uso `CadastrarLancamento` não precisa conhecer diretamente todas as ações que podem acontecer depois do cadastro.

**Por que usar handlers separados?**

Porque cada reação tem uma responsabilidade diferente. Se eu quiser adicionar outra reação ao evento, posso criar outro handler e inscrevê-lo no barramento, sem precisar colocar essa lógica dentro do caso de uso.

### Falhas nas reações aos eventos

No momento, o barramento trabalha de forma síncrona e não possui tratamento para isolar falhas dos handlers. Portanto, se um handler gerar uma exceção, ela é propagada para quem chamou o cadastro.

O lançamento já terá sido salvo no repositório antes da publicação do evento. Por isso, uma falha na reação não desfaz automaticamente o cadastro. O erro pode ser percebido pelo código que chamou o caso de uso, mas ainda não existe um mecanismo de repetição ou registro específico de falhas dos handlers.

Essa é uma limitação da implementação atual que poderia ser melhorada em uma versão futura.

### Atomicidade

O registro do lançamento é realizado pelo repositório em uma única operação. Porém, a gravação do lançamento e a execução dos handlers ainda não formam uma única transação atômica.

Se uma reação falhar depois do cadastro, o lançamento continua salvo. Para garantir que o evento também não seja perdido em uma aplicação maior, seria possível utilizar uma estratégia como Transactional Outbox, persistindo o evento junto com os dados da operação.

### O que ainda não está persistido?

Atualmente, os lançamentos podem ser armazenados em memória ou SQLite. Entretanto, o barramento de eventos, os registros de auditoria e as notificações são mantidos apenas em memória.

Os orçamentos também são disponibilizados em uma lista no Container, não possuindo ainda um cadastro e uma persistência próprios.

Para tornar o sistema mais completo, seria necessário persistir os orçamentos, as notificações e os registros de auditoria, além de armazenar os eventos pendentes caso fosse utilizada mensageria externa.

Um ORM poderia ser útil quando o sistema tivesse mais entidades relacionadas e operações de persistência mais complexas. Ele ajudaria a mapear os objetos para tabelas do banco, reduzindo a quantidade de código SQL manual. Para o projeto atual, o SQLite atende às necessidades e permite compreender melhor a persistência.

### Interface escolhida

A aplicação está organizada em casos de uso que podem ser chamados diretamente, sem depender de uma interface gráfica, menu interativo ou API REST implementada.

Escolhi manter essa estrutura porque o objetivo principal do projeto é trabalhar os conceitos de orientação a objetos e arquitetura. Os casos de uso recebem os dados e executam as operações financeiras.

Se futuramente fosse criado um menu ou uma API REST, a mudança ficaria principalmente na camada de entrada. As regras do domínio, os casos de uso, os repositórios e os handlers poderiam continuar sendo utilizados.

### Possível uso de mensageria externa

Se o sistema passasse a utilizar uma fila externa, seria necessário substituir ou adaptar a implementação do barramento em memória.

Os arquivos mais diretamente envolvidos seriam:

- `ecommerce/infraestrutura/barramento_em_memoria.py`: seria substituído ou complementado por uma implementação que se comunicasse com a fila externa.
- `ecommerce/composicao/container.py`: precisaria configurar e injetar o novo barramento.

A interface `BarramentoEventos`, o evento `LancamentoRegistrado` e os handlers poderiam continuar existindo. Poderiam ser necessárias adaptações para serializar os eventos e lidar com processamento assíncrono, mas as regras financeiras não precisariam depender da tecnologia da fila.

### O que eu mudaria se começasse novamente?

Se começasse o projeto novamente, planejaria desde o início a separação das camadas e a estrutura dos repositórios. Também organizaria os eventos e seus handlers desde a primeira versão, para evitar precisar adaptar partes antigas posteriormente.

Outra melhoria seria planejar melhor a persistência dos orçamentos e da auditoria, além de definir uma estratégia de tratamento de falhas e transações.

---

# PADRÃO BÔNUS — ADAPTER

### Padrão escolhido

Escolhi o padrão Adapter, aplicado à comunicação entre os casos de uso e as diferentes implementações de armazenamento.

**Qual era o problema antes do padrão?**

Antes da separação dos repositórios, o sistema poderia ficar dependente de uma forma específica de armazenar os lançamentos. Se a aplicação utilizasse diretamente comandos e detalhes do SQLite, seria necessário alterar os casos de uso para trocar a tecnologia de armazenamento.

**Como ficou depois?**

Criei a interface `RepositorioLancamentos`, que define as operações necessárias para trabalhar com lançamentos.

As classes `RepositorioLancamentosMemoria` e `RepositorioLancamentosSQLite` implementam esse contrato. Dessa forma, ambas podem ser utilizadas pelos casos de uso sem que eles precisem conhecer os detalhes internos de armazenamento.

O Container escolhe qual implementação será utilizada.

**A implementação está correta e testada?**

As duas implementações seguem a interface de repositório e possuem testes automatizados. Também existem testes dos casos de uso utilizando a abstração do repositório.

A troca entre memória e SQLite é feita pela configuração do Container, sem precisar alterar o código dos casos de uso.

**O que pesquisei e adaptei?**

Pesquisei o padrão Adapter para entender como ele permite que implementações diferentes sejam utilizadas por meio de uma interface esperada pelo restante do sistema.

Fontes consultadas:

- [Refactoring Guru — Adapter](https://refactoring.guru/design-patterns/adapter)
- [Design Patterns: Elements of Reusable Object-Oriented Software — Gang of Four](https://www.cin.ufpe.br/~bmo/AulasMotorola/Design%20Patterns%20Elements%20of%20Reusable%20Object-Oriented%20Software.pdf)

Adaptei o conceito para o projeto financeiro, utilizando o contrato do repositório como interface comum para as implementações de memória e SQLite.

**Qual foi o custo do padrão?**

O padrão trouxe mais organização e flexibilidade, mas também aumentou a quantidade de arquivos e classes. Foi necessário criar uma interface e manter implementações diferentes seguindo o mesmo contrato.

**Por que escolhi Adapter e não outro padrão?**

Considerei o Decorator, mas descartei porque não precisava adicionar responsabilidades extras ao repositório envolvendo várias camadas de comportamento. Meu problema principal era permitir que diferentes formas de armazenamento fossem utilizadas sem modificar os casos de uso.

Por isso, considerei o Adapter mais adequado ao problema trabalhado.

---

# TESTES E RESULTADO FINAL

O projeto possui testes automatizados utilizando pytest para verificar as regras financeiras, os casos de uso, os repositórios, a arquitetura, os eventos e seus handlers.

Na última execução da suíte completa, foram obtidos **145 testes passando**.

Para executar os testes:

```bash
python -m pytest -q
```

### Considerações finais

Durante os módulos, o projeto evoluiu de uma aplicação com classes financeiras para um sistema com estratégias, fábricas, serviços, repositórios, separação em camadas e eventos de domínio.

O principal aprendizado foi perceber que organizar um sistema não significa apenas criar mais classes, mas definir responsabilidades e fazer com que as partes trabalhem juntas sem depender desnecessariamente umas das outras.