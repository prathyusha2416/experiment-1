from Flask import Flask,render_template app=Flask(_name_)
@app.route("/")
home():
return render_template("index.html")
if__name__=='_main_':
  app.run(Debug=True,host='0.0.0.0',port=5000)
