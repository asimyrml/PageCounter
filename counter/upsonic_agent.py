from upsonic import Agent, Task
from upsonic.models.openai import OpenAIChatModel

# Ollama'daki model adı
MODEL_NAME = "llama3.2"  # `ollama list` çıktısına göre

# Upsonic model tanımı: Ollama'yı OpenAI uyumlu endpoint gibi kullanıyor.
# OLLAMA_BASE_URL env değişkeni:
#   http://localhost:11434/v1/
# olacak şekilde ayarlı varsayıyoruz.
model = OpenAIChatModel(
    model_name=MODEL_NAME,
    provider="ollama",
)

traffic_agent = Agent(
    name="TrafficLevelClassifier",
    model=model,
)


def classify_traffic_level(total_hits: int) -> str:
    """
    total_hits değerine göre trafik seviyesini (LOW / MEDIUM / HIGH)
    Upsonic agent ile sınıflandırır.
    Kullanıcıya direkt bu cevabı göstermiyoruz; sadece label olarak kullanıyoruz.
    """
    prompt = (
        "You are a traffic classification assistant for a single public web page. "
        "There is no authentication or user identification, you only see one integer: total_hits. "
        f"The page currently has total_hits = {total_hits}. "
        "Based on this number, classify the current traffic level into exactly one of these classes:\n"
        "- LOW\n"
        "- MEDIUM\n"
        "- HIGH\n"
        "Return only one of these words in uppercase, with no explanation, "
        "no punctuation, and no extra text."
    )

    task = Task(prompt)

    try:
        raw = str(traffic_agent.do(task)).strip().upper()
    except Exception:
        # Upsonic veya model patlarsa default MEDIUM dönelim.
        return "MEDIUM"

    # Çıktı saçmalasa bile en azından içinde hangi kelime geçtiğine bakıyoruz.
    if "LOW" in raw:
        return "LOW"
    if "HIGH" in raw:
        return "HIGH"
    if "MEDIUM" in raw:
        return "MEDIUM"

    # Hiçbiri yoksa yine default MEDIUM
    return "MEDIUM"
