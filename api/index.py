from flask import Flask, request, render_template
import urllib
import json

app=Flask(__name__)

@app.route('/')
def home():
  return 'Hello Vercel'
