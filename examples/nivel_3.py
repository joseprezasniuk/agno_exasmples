"""
Um agente especialista financeiro com a possibilidade de memoria na qual salva as preferencias do usuario.
"""
from dotenv import load_dotenv

load_dotenv()

from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.memory.v2.db.sqlite import SqliteMemoryDb
from agno.memory.v2.memory import Memory
from agno.tools.reasoning import ReasoningTools
from agno.tools.yfinance import YFinanceTools

memory = Memory (
    # Use esse modelo para criar e gerenciar a memoria do usuario.clear_memories=
    model=OpenAIChat(id="gpt-4o-mini"),
    # armazenamento das memorias do usuario em uma sqlite db
    db=SqliteMemoryDb(table_name="users_memories", db_file="tmp/agent.db"),
    # Desabilitamos a exclucao automatica
    delete_memories=True,
    clear_memories=True,
)

agent = Agent (
    model=OpenAIChat(id="gpt-4o-mini"),
    tools=[
        ReasoningTools(add_instructions=True),
        YFinanceTools(stock_price=True, analyst_recommendations=True, company_info=True, company_news=True)
    ],
    # id do usuario para armazenar as memorias
    user_id="Testeuser",
    instructions=[
        "Use sempre tabelas para apresentar as informacoes.",
        "Inclua as fontes de suas respostas.",
        "Inclua apenas um relatorio na sua respota e nenhum outro texto",
    ],
    memory=memory,
    enable_agentic_memory=True,
    markdown=True
)

if __name__ == "__main__":
    print("""
        ╔════════════════════════════════╗
        ║           AgentFina            ║
        ║  Digite 'sair' para encerrar.  ║
        ╚════════════════════════════════╝
        """)
    while True:
        try:
            question = str(input("> "))
            if question.lower() == "sair":
                print("\nTchau espero ter ajudado :)")
                break
            else:
                agent.print_response(question, stream=True,show_full_reasoning=True,stream_intermediate_steps=True)

        except KeyboardInterrupt:
                print("\nTchau espero ter ajudado :)")
                break
        except Exception as er:
            print(er)
