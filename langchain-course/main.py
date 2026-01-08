from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
load_dotenv()
def main():
    print("Hello from langchain-course!")


    information = """The Destroyer/Transformer: Destroys the universe for renewal, but also evil and ignorance, paving the way for liberation.
    The Yogi (Adiyogi): The first being to master yoga, meditating on Mount Kailash and teaching spiritual knowledge to sages.
    The Householder: Lives ascetically on Mount Kailash with his wife Parvati and sons Ganesha and Kartikeya, representing balance.
    Third Eye: Symbolizes wisdom, higher perception, and the power to destroy evil.
    Crescent Moon: Represents control over time and cycles.
    Ganga River: Flows from his matted hair, symbolizing purification.
    Damaru (Drum) & Trishul (Trident): His weapons, representing cosmic sound and the three gunas (qualities).
    Serpent (Vasuki): Worn around his neck, showing mastery over poison and the ego.
    Ashes & Tiger Skin: Signify detachment from the material world and fierce power.
    Nataraja: The cosmic dancer, representing the universe's rhythm.
    Ardhanarishvara: Half-male, half-female form with Parvati, symbolizing unity of masculine and feminine energies. """

    summary_templete = """
    given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """
    summary_prompt_templete = PromptTemplate(
        input_variables=["information"], template=summary_templete
    )
    llm = ChatOllama(temperature=0, model="gemma3:270m")
    chain = summary_prompt_templete | llm 

    response = chain.invoke(input={"information":information})
    print(response.content)

if __name__ == "__main__":
    main()


 