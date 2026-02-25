**Padrão usado para Abstração quando há a necessidade de subgrupos das subclasses feitas no padrão anterior devido a necessidade de sub-regras nas subclasses de transportes.**

---

**Exemplo: Irei adicionar ao script de entregas implementado no metodo anterior as novas regras de “familia” que neste caso servem como o ponto das sub-regras mencionadas.** 

- **Entrega Internacional:**
    - **Custo maior**
    - **valores em $**
    - **Notificação de retorno que está fazendo uma rota internacional**
- **Entrega nacional:**
    - **valores em R$**
    - **Notificação de retorno que está fazendo uma rota nacional**
    - **Custo menor**

**Desafio Prático: Logística Multicontexto**
**Objetivo: Criar um sistema que, ao escolher entre o subgrupo "Nacional" ou "Internacional", configure automaticamente a moeda, o custo e a mensagem de rota, mantendo a compatibilidade entre o meio de transporte (Aéreo, Marítimo ou Terrestre).**

**1. A Estrutura que você deve montar:**
**As Fábricas de Família (Abstract Factories):**

**Crie uma classe FabricaNacional e uma FabricaInternacional.**

**Ambas devem ter métodos para criar o seu transporte (Aéreo, Marítimo ou Terrestre).**

**As Sub-regras (O diferencial):**

**Ao criar o transporte via FabricaNacional, os objetos retornados devem calcular o frete em R$ e exibir a notificação de "Rota Nacional".**

**Ao criar via FabricaInternacional, os mesmos meios de transporte devem aplicar um multiplicador de custo (pela complexidade), converter o valor para $ e exibir "Rota Internacional".**

**2. O Fluxo de Interação:**
**O usuário decide o contexto (ex: contexto = "internacional").**

**O script instancia a Fábrica correspondente.**

**Essa Fábrica cria o transporte específico (ex: Aereo).**

**O resultado final deve mostrar o valor correto com o símbolo da moeda e a notificação de rota esperada.**