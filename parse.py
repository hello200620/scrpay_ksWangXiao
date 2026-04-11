from redis import Redis
from wangxiao.settings import *
client=Redis(host=REDIS_HOST,port=REDIS_PORT,db=REDIS_DB)
import json
from lxml import etree
import asyncio
import aiohttp
import aiofiles
import os


async def download_img(src,img_path):
    img_name=src.split('/')[-1]
    img_save_path=os.path.join(img_path,img_name)
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(src) as resp:
                content = await resp.content.read()
                async with aiofiles.open(img_save_path,mode='wb') as f:
                    await f.write(content)
        return src,img_save_path
    except Exception as e:
        print("报错",e)
        return "",""

async def process_img(question):
    content = question.get("content")
    text_analysis = question.get("text_analysis")
    p_list=question.get("p_list")
    p_name=question.get("p_name")
    img_path=os.path.join(*p_list,f"{p_name}_img")
    if not os.path.exists(img_path):
        os.makedirs(img_path,exist_ok=True)
    ct = etree.HTML(content)
    ta = etree.HTML(text_analysis)
    srcs = ta.xpath("//img/@src")
    srcs = srcs.extend(ct.xpath("//img/@src"))
    tasks=[]
    if srcs:
        for src in srcs:
            t=asyncio.create_task(download_img(src,img_path))
            tasks.append(t)
    results=await asyncio.gather(*tasks,return_exceptions=True)
    for src,save_path in results:
        xiangdui=os.path.join(*save_path.split("/")[-2:])
        question["content"]=content.replace(src,save_path)
        question["text_analysis"]=text_analysis.replace(src,save_path)
    return question

def make_markdown(question):
    p_list = question.get("p_list")
    p_name = question.get("p_name")
    content = question.get("content")
    text_analysis = question.get("text_analysis")
    path = os.path.join(*p_list)
    if not os.path.exists(path):
        os.makedirs(path,exist_ok=True)
    full_path = os.path.join(path, f"{p_name}.md")
    with open(full_path, "a", encoding='utf-8') as f:
        f.write(content)
        f.write("\n")
        f.write(text_analysis)
        f.write("\n")
        f.write("------")
        f.write("\n")



def main():
    while True:
        question=client.blpop("kaoshi:items")
        question=json.loads(question[1])
        question=asyncio.run(process_img(question))
        make_markdown(question)
        print("boom!")

if __name__ == '__main__':
    main()