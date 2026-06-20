def encriptar(texto): 
    cripto = {"A":"-*","B":"*---","C":"*-*-","D":"*--","E":"-","F":"--*-","G":"**-","H":"----","I":"--","J":"-***","K":"*-*","L":"-*--","M":"**","N":"*-","O":"***","P":"-**-","Q":"**-*","R":"-*-","S":"---","T":"*","U":"--*","V":"---*","W":"-**","X":"*--*","Y":"*-**","Z":"**--"}

    lista=[]
    frase= texto.split()
    for palabras in frase:
        for i in palabras:
            lista.append(cripto[i])
        lista.append(".")
    lista.pop(-1)
    lista =" ".join(lista)
    return lista

texto ="HOLLOW"
encriptar(texto)

def desencriptar(simbolos): 
    descripto = {"-*":"A", "*---":"B", "*-*-":"C", "*--":"D", "-":"E", "--*-":"F",  "**-":"G", "----":"H", "--":"I", "-***":"J", "*-*":"K", "-*--":"L", "**":"M", "*-":"N", "***":"O", "-**-":"P", "**-*":"Q", "-*-":"R", "---":"S", "*":"T", "--*":"U", "---*":"V", "-**":"W", "*--*":"X", "*-**":"Y", "**--":"Z"}
    descripto ["."] = " "

    lista=[]
    texto=simbolos.split(" ")
    for i in texto:
        lista.append(descripto[i])
    lista="".join(lista)
    lista=lista.replace(" . "," ")
    return lista 
desencriptar("** - . **- --* --- * -* . - -*-- . *-*- ---- *** *-*- *** -*-- -* * - . *-*- *** *- . **-* --* - --- ***")
print(desencriptar("** - . **- --* --- * -* . - -*-- . *-*- ---- *** *-*- *** -*-- -* * - . *-*- *** *- . **-* --* - --- ***"))
