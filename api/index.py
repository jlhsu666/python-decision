from flask import Flask, request, render_template
import urllib
import json

app=Flask(__name__)

@app.route('/')
def home():
  return render_template("form.html")

@app.route('/decision',methods=['GET','POST'])
def descision():
  data = {
        "Inputs": {
          "input1": [
            {
              "Pregnancies": request.values['p1'],
              "Glucose": request.values['p2'],
              "BloodPressure": request.values['p3'],
              "SkinThickness": request.values['p4'],
              "Insulin": request.values['p5'],
              "BMI": request.values['p6'],
              "DiabetesPedigreeFunction": 111,
              "Age": request.values['p7'],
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
  
  

