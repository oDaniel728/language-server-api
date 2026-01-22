# Contributing to language-server-api

Obrigado por considerar contribuir com o **language-server-api**!  
Este projeto existe para explorar RPC tipado, documentação automática e exposição controlada de sistemas — contribuições são muito bem-vindas.

---

## Como posso contribuir?

Você pode contribuir de várias formas:

- 🐞 reportando bugs
- 💡 sugerindo melhorias
- 🧩 adicionando funcionalidades
- 📚 melhorando a documentação
- 🧪 criando exemplos ou testes

---

## Abrindo uma Issue

Se você encontrou um problema ou tem uma ideia:

1. Acesse:  
   https://github.com/oDaniel728/language-server-api/issues
2. Clique em **New Issue**
3. Inclua:
   - descrição clara do problema ou ideia
   - comportamento esperado vs atual (se for bug)
   - exemplos de código, se possível
   - versão do Python e sistema operacional

Issues bem descritas facilitam muito a manutenção.

---

## Enviando um Pull Request

Para contribuir com código:

1. Faça um **fork** do repositório
2. Clone o fork:
   ```bash
   git clone https://github.com/seu-usuario/language-server-api.git
   cd language-server-api
   ```

3. Crie uma branch:

   ```bash
   git checkout -b feat/minha-melhoria
   ```
4. Faça suas alterações
5. Commit com mensagem clara:

   ```bash
   git commit -m "feat: descreve a mudança"
   ```
6. Envie para o GitHub:

   ```bash
   git push origin feat/minha-melhoria
   ```
7. Abra um Pull Request em:
   [https://github.com/oDaniel728/language-server-api/pulls](https://github.com/oDaniel728/language-server-api/pulls)

No PR, explique:

* o que foi alterado
* por que a mudança é necessária
* exemplos de uso, se aplicável

---

## Padrões de Código

Para manter consistência:

* Use **4 espaços** para indentação
* Prefira nomes claros e explícitos
* Funções públicas devem ter docstring
* Evite alterações grandes sem antes abrir uma issue
* Código deve ser legível antes de ser “esperto”

---

## Filosofia do Projeto

Ao contribuir, leve em conta:

* APIs explícitas > mágicas
* documentação faz parte da API
* segurança por design
* nada deve ser exposto sem registro explícito
* copiar/colar deve funcionar como “SDK”

Mudanças devem respeitar esses princípios.

---

## Testes e Exemplos

Ainda não há uma suíte formal de testes, mas:

* exemplos funcionais são altamente recomendados
* documentação automática deve continuar funcionando
* não quebre compatibilidade sem justificativa clara

---

## Conduta

* Seja respeitoso
* Discussões técnicas são bem-vindas
* Críticas devem ser construtivas
* O objetivo é aprender e evoluir o projeto

---

## Licença

Ao contribuir, você concorda que seu código será licenciado sob a mesma licença do projeto.

---

Obrigado por contribuir 🚀
Esse projeto cresce com cada ideia, teste e melhoria.
