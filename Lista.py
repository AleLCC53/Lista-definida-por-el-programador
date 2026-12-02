from Nodo import nodo
class Lista:
    #----Atributos----
    __cabeza:nodo
    #----Metodos----
    def __init__(self):
        self.__cabeza=None
        
    def cargar(self,Dato):
        newNodo=nodo(Dato)
        newNodo.set_sig(self.__cabeza)
        self.__cabeza=newNodo
    
    def recorrer(self):
        auxi=self.__cabeza
        while auxi is not None:
            print(auxi.get_Dato())
            auxi=auxi.get_sig()
    