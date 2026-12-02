class nodo:
    #----Atributos----
    __Dato:object
    __sig:nodo
    #----Metodos----
    def __init__(self,Dato):
        self.__Dato=Dato
        self.__sig=None
    def set_sig(self,siguiente):
        self.__sig=siguiente
    def get_Dato(self):
        return self.__Dato
    def get_sig(self):
        return self.__sig
        