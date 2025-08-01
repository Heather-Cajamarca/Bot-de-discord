import os
import requests 
import discord
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='*', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def saludo(ctx, nombre):
    await ctx.send(f"Hola {nombre} bienvenido a mi servidor")

@bot.command()
async def usuario(ctx):
    await ctx.send(f"Hola {ctx.author.mention} bienvenido a discord")

@bot.command()
async def suma(ctx, numero1:int, numero2:int):
    await ctx.send(f"La suma es: {numero1 + numero2}")

@bot.command()
async def resta(ctx, numero1:int, numero2:int):
    await ctx.send(f"La resta es: {numero1 - numero2}")

@bot.command()
async def multiplicacion(ctx, numero1:int, numero2:int):
    await ctx.send(f"La multiplicacion es: {numero1 * numero2}")

@bot.command()
async def division(ctx, numero1:int, numero2:int):
    await ctx.send(f"La division es: {numero1 / numero2}")

@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)

@bot.command()
async def mem(ctx):
    with open('imagenes/meme1.jpeg', 'rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

@bot.command()
async def ham(ctx):
    hamsters = os.listdir('hams')
    with open(f'hams/{random.choice(hamsters)}', 'rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

@bot.command()
async def mem1(ctx):
    memes = os.listdir('imagenes')
    with open(f'imagenes/{random.choice(memes)}', 'rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''Una vez que llamamos al comando duck, 
    el programa llama a la función get_duck_image_url'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def poke(ctx,arg):
    try:
        pokemon = arg.split(" ",1)[0].lower()
        result = requests.get("https://pokeapi.co/api/v2/pokemon/"+pokemon)
        if result.text == "Not Found":
            await ctx.send("Pokemon no encontrado")
        else:
            image_url = result.json()["sprites"]["front_default"]
            print(image_url)
            await ctx.send(image_url)

    except Exception as e:
        print("Error:", e)
@poke.error
async def error_type(ctx,error):
    if isinstance(error,commands.errors.MissingRequiredArgument):
        await ctx.send("Tienes que darme un pokemon")

@bot.command()
async def contaminacion(ctx):
    await ctx.send(f"""
    Hola, soy un bot {bot.user}!
    """)# esta linea saluda
    await ctx.send("Quieres hablar de la contaminacion?")
    # Esperar la respuesta del usuario
    def check(message):
        return message.author == ctx.author and message.channel == ctx.channel and message.content in ['si', 'no']
    response = await bot.wait_for('message', check=check)
    if response:
        if response.content == 'si':
            await ctx.send("""
    Es la presencia o introducción de sustancias nocivas en el medio ambiente que afectan negativamente
    la salud de los seres vivos y el equilibrio natural. Puede ocurrir en el aire, el agua,
    el suelo o incluso por ruido o luz excesiva.
                        """)   
        else:
            await ctx.send("Está bien, si alguna vez necesitas saber sobre que es la contaminación, estaremos en contacto.")
    else:
        await ctx.send("Lo siento, no pude entender tu respuesta. Inténtalo de nuevo.")
 
    await ctx.send("Quieres conocer algunos ejemplos de contaminación, responde 'sí' o 'no'.")
    def check1(message):
        return message.author == ctx.author and message.channel == ctx.channel and message.content in ['si', 'no']
    response1 = await bot.wait_for('message', check=check1)
    if response1:
        if response1.content == "si":
            await ctx.send("1. contaminación del aire") 
            await ctx.send("2. contaminación del agua") 
            await ctx.send("3. contaminación del suelo") 
            await ctx.send("4. contaminación acustica")
            await ctx.send("5. contaminación termica") 
            await ctx.send("6. contaminación luminica") 
            await ctx.send("7. contaminación visual") 
 
        else:
            await ctx.send("Está bien, si alguna vez necesitas conocer los tipos de contaminación, me avisas.")
    else:
        await ctx.send("Lo siento, no pude entender tu respuesta. Inténtalo de nuevo.")
 
    await ctx.send("Deseas ver una imagen sobre un ejemplo de contaminación?")
    def check2(message):
        return message.author == ctx.author and message.channel == ctx.channel and message.content in ['si', 'no']
    response2 = await bot.wait_for('message', check=check2)
    if response2:
        if response2.content == "si":
            with open('comida.jpg', 'rb') as f:
                picture = discord.File(f)
 
            await ctx.send(file=picture)
        else:
            await ctx.send("Esta bien!")
    else:
        await ctx.send("Lo siento, no pude entender tu respuesta. Inténtalo de nuevo.")
