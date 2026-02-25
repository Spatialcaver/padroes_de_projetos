**Padrão usado para permitir maior versatilidade de subclasses de uma determinada função com padrões ou regras diferentes. 

EXEMPLO:**

---

Uma Classe **Transporte** vai receber os atributos intangíveis de uma entrega(frete) neste exemplo são **Distancia** e **Prazo**


o objetivo do desafio é implementar um metodo de criação de rotas que receba o tipo de entrega e seus atributos e retorne o objeto de entrega com seus atributos calculados.

Requisitos do Script:
Interface/Classe Base: Crie uma classe chamada Notificacao com um método enviar(mensagem).

Subclasses (Os produtos):

NotificacaoEmail: Deve imprimir "Enviando E-mail: [mensagem]".

NotificacaoSMS: Deve imprimir "Enviando SMS: [mensagem]".

A Fábrica (O Factory Method):

Crie uma classe NotificacaoFactory.

Ela deve ter um método estático criar_notificacao(tipo).

Se o tipo for "email", retorna a instância de NotificacaoEmail.

Se o tipo for "sms", retorna a instância de NotificacaoSMS.

O Script Principal (Uso):

O script deve receber uma lista de tipos: ["email", "sms", "email"].

Deve percorrer essa lista, usar a Fábrica para criar o objeto e chamar o método enviar("Seu boleto está disponível!").