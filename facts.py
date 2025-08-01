import json
import requests 
from pywebio.input import *
from pywebio.output import *
from pywebio.session import * 

def get_fun_fact(_):
    # clear screen
    clear()
    
    # put HTML content for fact generator header
    put_html(
        '<p align="left">'
        '<h2><img src="https://media.geeksforgeeks.org/wp-content/uploads/20210720224119/MessagingHappyicon.png" width="7%"> Fun Fact Generator</h2>'
        '</p>'
    )
    
    # URL from where data is fetched
    url = "https://uselessfacts.jsph.pl/random.json?language=en"
    
    # use GET request
    response = requests.get(url) 
    
    # Load request in json file 
    data = json.loads(response.text)
    
    # save text from data dictionary into fact
    useless_fact = data['text']
    
    # UI stuff
    style(put_text(useless_fact), 'color:blue; font-size: 30px')
    
    # click button
    put_buttons(
        [dict(label='Click me', value='outline-success', color = 'outline-success')],
        onclick=get_fun_fact
    )
    
# Driver function
if __name__ == '__main__':
    # heading 
    put_html(
        '<p align="left">'
        '<h2><img src="https://media.geeksforgeeks.org/wp-content/uploads/20210720224119/MessagingHappyicon.png" width="7%"> Fun Fact Generator</h2>'
        '</p>'
    )
    
    # hold session and put click button
    put_buttons(
        [dict(label='Click me', value='outline-success', color='outline-success')],
        onclick=get_fun_fact
    )
    hold()