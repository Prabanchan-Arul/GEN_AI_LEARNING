with open("data/Aitexts.csv","w") as file:
    file.write("user_input,ai_response\n")
    file.write("Hello, how are you?,I am fine, thank you!\n")
    file.write("What is your name?,I am an AI language model created by OpenAI.\n")
    file.write("Can you tell me a joke?,Sure! Why did the scarecrow win an award? Because he was outstanding in his field!\n")
    file.write("What is the capital of France?,The capital of France is Paris.\n")
    file.write("What is the largest mammal?,The blue whale is the largest mammal.\n")
    file.write("What is the speed of light?,The speed of light is approximately 299,792 kilometers per second.\n")
    file.write("What is the tallest mountain?,Mount Everest is the tallest mountain in the world.\n")
    file.write("What is the smallest country?,The smallest country in the world is Vatican City.\n")

# read the csv file
import csv 
with open("data/Aitexts.csv","r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# append in csv file
import csv
with open("data/Aitexts.csv","a",newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["What is the largest ocean?","The Pacific Ocean is the largest ocean."])
    writer.writerow(["What is the smallest continent?","The smallest continent is Australia."])

#after update the csv file read the csv file
import csv
with open("data/Aitexts.csv","r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# append and read in csv file
import csv
with open("data/Aitexts.csv","a+",newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["how many planets are in the solar system?","There are 8 planets in the solar system."])
    file.seek(0)
    reader = csv.reader(file)
    for row in reader:
        print(row)