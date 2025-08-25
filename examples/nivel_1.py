"""
Este agente, diferente do nível 0, possui ferramentas simples e é capaz de realizar consultas de ações (stocks), retornando os resultados em formato de tabela.
"""
# Bibliotecas necessarias
from dotenv import load_dotenv
from textwrap import dedent

#Carrega .env
load_dotenv()

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.yfinance import YFinanceTools

agent = Agent(
    model=OpenAIChat(id="gpt-4o-mini"),
    name="Financeiro",
    tools=[YFinanceTools(stock_price=True)],
    # Importante utilizar o dedet pois ele diminui a quantidade de tokens eviados em prompt grandes faz muitaa diferenca.
    instructions=dedent("""\
        Use tables to display data. Don't include any other text.
        # Rules:
            - Respond in Portguese.
    """),
    #debug_mode=True,
    markdown=True

)

# Exibir menu
print("""
╔════════════════════════════════╗
║    💸 Agente financeiro 💸     ║
║  Digite 'sair' para encerrar.  ║
╚════════════════════════════════╝
""")

# Comeca loop para inicar chat
while True:
    try:
        question = str(input("O que gostaria de saber sobre o mercado financeiro hoje?\n> "))
        if question.lower() == "sair":
            break
        else:
            agent.print_response(question, stream=True)
    except KeyboardInterrupt:
        print("\nTchau espero ter ajudado :)")
        break
    except Exception as er:
        print(f"Ocorreu um erro\n> {er}")
