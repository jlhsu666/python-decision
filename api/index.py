from flask import Flask, request, render_template
import urllib.request
import urllib.error
import json

import os
app=Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__),'templates'))

@app.route('/', methods=['GET','POST'])
@app.route('/api/index.py', methods=['GET','POST'])
@app.route('/api', methods=['GET','POST'])
@app.route('/api/', methods=['GET','POST'])
def home():
  if request.method=='POST':
    return descision()
  return render_template("form.html")

@app.route('/decision',methods=['GET','POST'])
@app.route('/api/decision',methods=['GET','POST'])
def descision():
  data = {
        "Inputs": {
          "input1": [
            {
              "Pregnancies": 0,
              "Glucose": 137,
              "BloodPressure": 40,
              "SkinThickness": 35,
              "Insulin": 168,
              "BMI": 43.1,
              "DiabetesPedigreeFunction": 2.288,
              "Age": 33,
              "Outcome": 1
            }
          ]
        },
        "GlobalParameters": {}
    }
  body = str.encode(json.dumps(data))
  url = 'http://20.78.44.206:80/api/v1/service/deploy1228/score'
  api_key = 'qfRzgadQ4Og1FtSKwFdZ1RhgP7cU296N'

  headers = {'Content-Type':'application/json','Authorization':('Bearer ' + api_key)}
  req = urllib.request.Request(url, body, headers)

  htmlstr = "<html><body>"
  try:
    response = urllib.request.urlopen(req)
    result = json.loads(response.read())
    htmlstr = htmlstr + "依據您輸入的參數，經過我們的決策模型比對分析，罹患糖尿病的機率為："
    htmlstr = htmlstr + str(result['Results']['WebServiceOutput0'][0]['Scored Labels'])

  except urllib.error.HTTPError as error:
    print("The request failed with status code: " + str(error.code))
    print (error.info())
    
  htmlstr = htmlstr + "</body></html>"
  return htmlstr 
  
  



@app.route('/<path:path>', methods=['GET','POST'])
def catch_all(path):
  if path.rstrip('/').endswith('decision'):
    return descision()
  return home()
