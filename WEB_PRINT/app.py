import ctypes
from time import sleep
from flask import Flask, jsonify, request
from PyQt5 import Qt
import win32api
import win32print
from datetime import datetime


app = Flask(__name__)

tsclibrary = ctypes.WinDLL("C://123//TSCLIB.dll");
def win_print(filename, printer_name = None):
    if not printer_name:
        printer_name = win32print.GetDefaultPrinter()
    out = '/d:"%s"' % (printer_name)
    win32api.ShellExecute(0, "print", filename, out, ".", 0)


def grouper(iterable, n):
    return [iterable[x:x+n] for x in range (0, len(iterable), n)]

def split_string_into_groups(input_string, max_chars):
    words = input_string.split()
    result = []
    current_group = ""
    
    for word in words:
        if len(current_group) + len(word) <= max_chars:
            current_group += f"{word} "
        else:
            result.append(current_group.strip())
            current_group = f"{word} "
    
    if current_group:
        result.append(current_group.strip())
    
    return result
def clear_buffer():
    tsclibrary.clearbuffer()

def print_korob(data,now):
    tsclibrary.sendcommandW("SIZE 75 mm, 120 mm");
    tsclibrary.sendcommandW("GAP 2 mm, 0 mm");
    tsclibrary.sendcommandW("DIRECTION 1");
    tsclibrary.sendcommandW("CLS");
    clear_buffer()
    l = split_string_into_groups(data['apteka'], 25) 
    print(data['apteka'])
    i = 600
    for item in l:
        tsclibrary.windowsfontW(str(i),"2","80","270", "2", "1", "Arial",item);
        i = i-60;

    i=i-35;
    ad = split_string_into_groups(data['addres'], 50)
    for item in ad:
        tsclibrary.windowsfontW(str(i),"2","40","270", "0", "0", "Arial",item);
        i = i-50;

    i=i-20;
    tsclibrary.windowsfontW(str(i),"260","80","270", "2", "1", "Arial",data['nakl']);
    #i=i-110;
    tsclibrary.barcodeW(str(i),"10","128","60","10","90","2","4",data['nomer']); 
    tsclibrary.windowsfontW(str(i),"650","60","270", "0", "0", "Arial",data['nomer'][5:8]+'-'+data['nomer'][8:]);
        
    p = split_string_into_groups(data['prep'], 40) 
    i = i-40-80;
    for item in p:
        tsclibrary.windowsfontW(str(i),"5","48","270", "0", "0", "Arial",item);
        i = i-40;

    if(i-80 > 300):
        i=i-40;
        tsclibrary.windowsfontW(str(i),"310","72","270", "2", "0", "Arial",data['temp']);
        i=i-60;
        tsclibrary.windowsfontW(str(i),"200","72","270", "2", "0", "Arial",data['temp1']);
    else:
        i=i-40;
        tsclibrary.windowsfontW(str(i),"10","72","270", "2", "0", "Arial",data['temp']);
        tsclibrary.windowsfontW(str(i),"400","72","270", "2", "0", "Arial",data['temp1']);



    tsclibrary.windowsfontW("55","350","50","270", "2", "1", "Arial",data['otdel']);

    tsclibrary.windowsfontW("45","5","30","270", "0", "0", "Arial",data['sbor']);
    tsclibrary.windowsfontW("45","700","30","270", "0", "0", "Arial",now);
    tsclibrary.printlabelW("1","1");
    tsclibrary.closeport();
def print_termo(data,now):
    tsclibrary.sendcommandW("SIZE 75 mm, 120 mm");
    tsclibrary.sendcommandW("GAP 2 mm, 0 mm");
    tsclibrary.sendcommandW("DIRECTION 1");
    tsclibrary.sendcommandW("CLS");
    clear_buffer()
    l = split_string_into_groups(data['apteka'], 25) 

    i = 600
    print(data['apteka'])
    for item in l:
        tsclibrary.windowsfontW(str(i),"2","80","270", "2", "1", "Arial",item);
        i = i-60;

    i=i-35;
    ad = split_string_into_groups(data['addres'], 50) 
    for item in ad:
        tsclibrary.windowsfontW(str(i),"2","40","270", "0", "0", "Arial",item);
        i = i-50;

    i=i-20;
    tsclibrary.windowsfontW(str(i),"260","80","270", "2", "1", "Arial",data['nakl']);
    #i=i-110;
    tsclibrary.barcodeW(str(i),"10","25","60","10","90","2","4",data['nomer']); 
    tsclibrary.windowsfontW(str(i),"650","60","270", "0", "0", "Arial",data['nomer'][5:8]+'-'+data['nomer'][8:]);
        
    i=i-50;
    if(i-80 > 300):
        i=i-40;
        tsclibrary.windowsfontW(str(i),"310","72","270", "2", "0", "Arial",data['temp']);
        i=i-60;
        tsclibrary.windowsfontW(str(i),"100","72","270", "2", "0", "Arial",data['temp2']);
    else:
        i=i-40;
        tsclibrary.windowsfontW(str(i),"10","72","270", "2", "0", "Arial",data['temp']);
        tsclibrary.windowsfontW(str(i),"100","72","270", "2", "0", "Arial",data['temp2']);

    tsclibrary.windowsfontW("55","350","50","270", "2", "1", "Arial",data['otdel']);
    tsclibrary.windowsfontW("45","5","30","270", "0", "0", "Arial",data['sbor']);
    tsclibrary.windowsfontW("45","700","30","270", "0", "0", "Arial",now);
    tsclibrary.printlabelW("1","1");
    tsclibrary.closeport();
@app.route('/print', methods=['POST'])
def create_user():
    
    data = request.get_json()
    tod = datetime.today()
    s = str(tod.year)
    s = s[2:] 
    now = datetime.today().strftime('%d-%m-%Y %H:%M:%S')
    
    
    if(data['tip'] == "1"):
        tsclibrary.openportW("TSC TE200");
        status = tsclibrary.usbportqueryprinter()
        print(status)
        if(status == 0):
            print_korob(data,now)
            return jsonify("TRUE"), 201
        else:
            return jsonify("TRUE"), 202
    else:
        tsclibrary.openportW("TSC TE200");
        status = tsclibrary.usbportqueryprinter()
        print(status)
        if(status == 0):
            print_termo(data,now)
            return jsonify("TRUE"), 201
        else:
            return jsonify("TRUE"), 202
    #return jsonify("TRUE"), 201


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
