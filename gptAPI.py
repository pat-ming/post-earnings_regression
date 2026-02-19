# from openai import OpenAI
#import pdfplumber
#from bs4 import BeautifulSoup
#import requests


exitCommands = ["exit", "quit", "bye", "stop"]

client = OpenAI(
  api_key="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"
)

# this method is what actually communicates with ChatGPT through the API and returns text.
def chatWithGPT(prompt):
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        store=True,
        messages=[
            {"role": "user", "content": prompt}
        ],
    )
    # we write .content here to extract only the important information, which is what ChatGPT outputs as a string. there's other useless shit.
    return completion.choices[0].message.content

def extractPDF(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        text = "\n".join(page.extract_text() for page in pdf.pages if page.extract_text())
    return text


# not really sure this works... I'll have to figure it out later.
def extractLink(s):
    try:
        response = requests.get(s, headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "lxml")

        for element in soup(["script", "style"]):
            element.decompose()

        text = soup.get_text(seperator=" ", strip=True)
        return text
    except:
        return None

"""Okay this is a three step process:
1. extract the webpage HTML
2. extract the main content from the HTML
3. run it through API"""

#1. getHTML
def getHTML(url):
    headers = {"user-agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.text
    else:
        return None
#2 getText
def getText(html):
    soup = BeautifulSoup(html, "html.parser")
    paragraph = soup.find("p")
    text = "\n".join(p.get_text() for p in paragraph)
    return text
#3 run through chatGpt




#usually is True, but set to false for now so we can test other functionality.

a = 0

while a == 1:
    prompt = input("User: ")
    if prompt.lower() in exitCommands:
        break
    else:
        print("ChatGPT: " + chatWithGPT(prompt))

def extractScoresPDF():
    choice = input("General or PDF or links?: ")
    temp = choice.replace(" ","")
    score = []
    pdfNames = []
    pdfScores = []
    n = 1
    if temp.lower() == "pdf":
        while True:
            name = input("Name of PDF " + str(n) + ": ")
            n += 1
            if name in exitCommands:
                break
            else:
                pdfNames.append(name)
        for i in pdfNames:
            pdfScores.append(extractPDF("/Users/patrickming/Documents/TestGPTAPIPDFs/" + i + ".pdf"))
    elif temp.lower() == "general":
        while True:
            prompt = input("User: ")
            if prompt.lower() in exitCommands:
                break
            else:
                print("ChatGPT: " + chatWithGPT(prompt))
    elif temp.lower() == "link" or temp.lower() == "links":
        while True:
            prompt = input("Paste URL: ")
            if prompt.lower() in exitCommands:
                break
            else:
                returnedText = getHTML(prompt)
                summaryText = getText(returnedText)
                response = chatWithGPT("If you could rate this link from -1 to 1, where -1 is really negative, 0 is neutral, and 1 is very positive, what would you rate it? Output a sentence long explanation and a score with 3 sig figs of precision. Here's the text: " + summaryText)
                print(response)
    else:
        print("Error. Please enter either 'pdf' or 'general', run again!")

    if temp.lower() == "pdf":
        for i in pdfScores:
            text = chatWithGPT("If you could rate this paper from -1 to 1, where -1 says that this paper is very negative on the topic, 0 says this paper is neutral, and 1 being very positive, what would you grade it? Output the stock that this article references, as well as it's score in the format 'STOCK_NAME SCORE'. For your score, please output 3 significant figures of precision. Here is the text: " + i)
            placeHolder = text.split(" ")
            score.append(placeHolder)

    if len(score) == 0:
        return None
    else:
        return score

# print(extractScoresPDF())
