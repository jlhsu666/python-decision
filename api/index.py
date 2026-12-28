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
              "Pregnancies": float(request.form.get("p1") or 0),
              "Glucose": float(request.form.get("p2") or 137),
              "BloodPressure": float(request.form.get("p3") or 40),
              "SkinThickness": float(request.form.get("p4") or 35),
              "Insulin": float(request.form.get("p5") or 168),
              "BMI": float(request.form.get("p6") or 43.1),
              "DiabetesPedigreeFunction": 2.288,
              "Age": float(request.form.get("p7") or 33),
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
    response = urllib.request.urlopen(req, timeout=10)
    result = json.loads(response.read())
    htmlstr = htmlstr + "依據您輸入的參數，經過我們的決策模型比對分析，罹患糖尿病的機率為："
    htmlstr = htmlstr + str(result['Results']['WebServiceOutput0'][0]['Scored Labels'])

  except Exception as error:
    htmlstr = htmlstr + "決策模型服務目前沒有回應（" + type(error).__name__ + "），請稍後再試。表單已成功送出，輸入資料為：" + str(dict(request.form))
    
  htmlstr = htmlstr + "</body></html>"
  return htmlstr 
  
  



@app.route('/<path:path>', methods=['GET','POST'])
def catch_all(path):
  if path.rstrip('/').endswith('decision'):
    return descision()
  return home()
