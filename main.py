from typing import Annotated
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import pandas as pd
import io
import seaborn
from gigachat import GigaChat
import matplotlib.pyplot as plt
from tokens import gigachat_token



giga = GigaChat(
   credentials=gigachat_token,
)






app = FastAPI()


app.mount("/static", StaticFiles(directory="static"))
@app.get("/")
def start():
    return HTMLResponse("""<!DOCTYPE html>
<html>
    <head>
        <meta charset="utf-8">
        <title>Отправка файлов для аналитики</title>
    </head>
    <body>
        <form enctype="multipart/form-data" method="post" action="/uploadfile/" >
            <p>
                <input type="file" name="file" />
            </p>
            <p>
                <input type="submit" value="Отправить" />
            </p>
        </form>
    </body>
</html>""")


@app.post("/uploadfile/")
async def create_upload_file(file: UploadFile | None = None):
    if not file:
        return {"error": "Файл не загружен"}
    
    try:
        contents = await file.read()
        df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        response = giga.chat(f"{df.head(10)} - вот первые десять строк датасета, напиши начальные гипотезы по данным и дай советы по обработке, ответ выдай сугубо(некаких комменатриев) в качестве нескольких Divов из HTML и ничего более ")

       
        deepcock = response.choices[0].message.content
        # Берем первые 10 строк и создаем красивую HTML таблицу с pandas styling
        #html_table = df.head().to_html()
        #semen = seaborn.load_dataset(df)
        seaborn.pairplot(df.head(100))
        plt.savefig('./static/semen.jpg')
        return HTMLResponse(f"""<!DOCTYPE html>
<html>
    <head>
        <meta charset="utf-8">
        <title>Отправка файлов для аналитики</title>
        
    </head>
    <body>
       {deepcock}
       <form enctype="multipart/form-data" method="get" action="/download/" >
            
            <p>
                <input type="submit" value="скачать" />
            </p>
        </form>
                       </body>
</html>





""")
        # return FileResponse("static/semen.jpg", 
        #                 filename="graph.jpg", 
        #                 media_type="application/octet-stream")
        
    except Exception as e:
        return {"error": f"Ошибка: {str(e)}"}
    

@app.get("/download")
async def download():
     return FileResponse("static/semen.jpg", 
                        filename="graph.jpg", 
                        media_type="application/octet-stream")