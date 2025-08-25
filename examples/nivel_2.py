"""
Basicamente um agente especializado na documentacao do agno disponivel em forma de rag para consulta do mesmo junto ao sistema de armazenamento de sessoes em sqlite.
"""
#Carrega pacotes adicionais
from dotenv import load_dotenv 
from textwrap import dedent

load_dotenv()

#carrega pacotes do agno
from agno.agent import Agent
from agno.embedder.openai import OpenAIEmbedder
from agno.knowledge.url import UrlKnowledge
from agno.models.openai import OpenAIChat
from agno.storage.sqlite import SqliteStorage
from agno.vectordb.lancedb import LanceDb, SearchType

# Carrega e configura base de conhecimento usando o lancedb na pasta tmp e utliza como base para base a url da doucmentacao do ango.
knowledge = UrlKnowledge (
    urls=["https://docs.agno.com/introduction.md"],
    vector_db=LanceDb(
        uri="tmp/lancedb",
        table_name="agno_docs_lance", 
        search_type=SearchType.hybrid,
        embedder=OpenAIEmbedder(id="text-embedding-3-small", dimensions=1536)
    )
)

#Define o armazenamento da sessoes do agente usando sqlite
storage = SqliteStorage(table_name="agent_session", db_file="tmp/agent.db",)

agent = Agent(
    name="Agno assitente",
    model=OpenAIChat(id="gpt-4o-mini"),
    instructions=[
        "Search your knowledge before answering the question.",
        dedent("""\
            Only include the output in your response. No other text.
            # Rules:
                - Respond in Portguese.
        """),
    ],
    knowledge=knowledge,
    storage=storage,
    add_datetime_to_instructions=True,
    # Adiciona historico de chat para as mensagens.
    add_history_to_messages=True,
    # Numero de historicos salvos
    num_history_runs=3,
    markdown=True
)

if __name__ == "__main__":
        agent.knowledge.load(recreate=False)
        print("""
            ╔════════════════════════════════╗
            ║           RoboAgno             ║
            ║  Digite 'sair' para encerrar.  ║
            ╚════════════════════════════════╝
            """)

        while True:
            try:
                question = str(input("Qual sua duvida sobre o agno?\n> "))
                if question.lower() == "sair":
                    break
                agent.print_response(question, stream=True)
            except KeyboardInterrupt:
                print("\nTchau espero ter ajudado :)")
                break

            except Exepction as er:
                print(er)