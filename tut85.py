import argparse
import requests

url = "https://example.com/large_file.zip"
response = requests.get(url, stream=True)

with open("large_file.zip", "wb") as f:
    for chunk in response.iter_content(chunk_size=8192):
        if chunk:
            f.write(chunk)   


parser=argparse.ArgumentParser()
  # add comand linearguments
parser.add_argument("url" , help="url to download file")
parser.add_argument("output" , help="by which name you want to save file")
 #parse the arguments
args=parser.parse_args()

#use arg in your code
print(args.url)
print(args.output)