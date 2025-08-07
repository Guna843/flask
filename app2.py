from flask import Flask,render_template,redirect,url_for,request
from Flask_Mail import Mail,Message

app=Flask(__name__)
app.config['MAIL_SERVER'] = "smtp@gmail.com"
app.config['MAIL_PORT'] = 534
app.config['MAIL_USERNAME'] = "gunasellamuhtu.124@gmail.com"
app.config['MAIL_PASSWORD'] = "ntvcpvuvwsbbcojt"
app.config['MAIL_USE_TLS'] = True
#ntvc pvuv wsbb cojt

@app.route("/send",method=['GET''POST'])
def sendmail():
    if request.method=="POST":
        get_mail_id=request.form.get("mailid")
        get_info=request.form.get("receiver")
   
   
        msg=Message("subject",sender=get_mail_id,recipient=[get_info])
        msg.body="hi,this is the mail sent by using for flask web application"
    
        mail.send(msg)

        return "Mail send..!1"

    return render_template("mail.html") 

if __name__=='__main__':
    app.run(debug=True)

    


