import ctypes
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

@app.route('/print', methods=['POST'])
def create_user():
    data = request.get_json()
    tod = datetime.today()
    s = str(tod.year)
    s = s[2:] 
    now = datetime.today().strftime('%d-%m-%Y %H:%M:%S')

    if(data['tip'] == "1"):
        tsclibrary.openportW("TSC TE200");
        tsclibrary.sendcommandW("SIZE 75 mm, 120 mm");
        tsclibrary.sendcommandW("GAP 2 mm, 0 mm");
        tsclibrary.sendcommandW("DIRECTION 1");
        tsclibrary.sendcommandW("CLS");

        l = grouper(data['apteka'],15)
        i = 5
        for item in l:
            tsclibrary.windowsfontW("15",str(i),"80","0", "0", "0", "Arial",item);
            i = i+60;
        i=i+30;
        tsclibrary.windowsfontW("180",str(i),"60","0", "0", "0", "Arial",data['nakl']);
        i=i+110;
        tsclibrary.barcodeW("15",str(i),"25","40","10","0","2","4",data['nomer']); 
        tsclibrary.windowsfontW("300",str(i),"60","0", "0", "0", "Arial",data['nomer'][5:8]+'-'+data['nomer'][8:]);
        
        p = grouper(data['prep'],24)
        i = i+40+40;
        for item in p:
            tsclibrary.windowsfontW("15",str(i),"48","0", "0", "0", "Arial",item);
            i = i+40;

        
        i=i+40;
        tsclibrary.windowsfontW("145",str(i),"72","0", "0", "0", "Arial",data['temp']);
        i=i+60;
        tsclibrary.windowsfontW("60",str(i),"72","0", "0", "0", "Arial",data['temp1']);

        tsclibrary.windowsfontW("150","850","50","0", "0", "0", "Arial",data['otdel']);

        tsclibrary.windowsfontW("20","900","30","0", "0", "0", "Arial",data['sbor']);
        tsclibrary.windowsfontW("350","900","30","0", "0", "0", "Arial",now);
        #tsclibrary.windowsfontW("10","800","72","0", "0", "0", "Arial",data['temp2']);
        #print_image("xr.BMP",10,600,1);
    
        #tsclibrary.sendcommandW("PUTBMP 19,15,\"xr.BMP\"");
        tsclibrary.printlabelW("1","1");
        tsclibrary.closeport();
    else:
        tsclibrary.openportW("TSC TE200");
        tsclibrary.sendcommandW("SIZE 75 mm, 120 mm");
        tsclibrary.sendcommandW("GAP 2 mm, 0 mm");
        tsclibrary.sendcommandW("DIRECTION 1");
        tsclibrary.sendcommandW("CLS");

        l = grouper(data['apteka'],15)
        i = 5
        for item in l:
            tsclibrary.windowsfontW("15",str(i),"80","0", "0", "0", "Arial",item);
            i = i+60;
        i=i+30;
        tsclibrary.windowsfontW("180",str(i),"60","0", "0", "0", "Arial",data['nakl']);
        i=i+110;
        tsclibrary.barcodeW("15",str(i),"25","40","10","0","2","4",data['nomer']); 
        tsclibrary.windowsfontW("300",str(i),"60","0", "0", "0", "Arial",data['nomer'][5:8]+'-'+data['nomer'][8:]);
        

        
        i=i+40;
        tsclibrary.windowsfontW("145",str(i),"72","0", "0", "0", "Arial",data['temp']);
        i=i+60;
        tsclibrary.windowsfontW("15",str(i),"72","0", "0", "0", "Arial",data['temp2']);

        tsclibrary.windowsfontW("150","850","50","0", "0", "0", "Arial",data['otdel']);
        tsclibrary.windowsfontW("20","900","30","0", "0", "0", "Arial",data['sbor']);
        tsclibrary.windowsfontW("350","900","30","0", "0", "0", "Arial",now);
        #tsclibrary.windowsfontW("10","800","72","0", "0", "0", "Arial",data['temp2']);
        #print_image("xr.BMP",10,600,1);
    
        #tsclibrary.sendcommandW("PUTBMP 19,15,\"xr.BMP\"");
        tsclibrary.printlabelW("1","1");
        tsclibrary.closeport();
    return jsonify("TRUE"), 201


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
