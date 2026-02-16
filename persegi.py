class Persegi_panjang:
    
    # menginisialisasi klas
    def __init__(self,panjang=1,lebar=1):
        self._panjang = panjang ## instance variabel
        self._lebar = lebar     ## instance_variabel
    
    # mutator methods
    def setPanjang(self,panjang):
        self._panjang=panjang
    
    def setLebar(self,lebar):
        self._lebar=lebar
        
    # accessor methods
    def getPanjang(self):
        return self._panjang
    
    def getLebar(self):
        return self._lebar
    
    # metode menghitung luas
    def luas(self):
        return self._panjang * self._lebar
    
    def keliling(self):
        return 2*(self._panjang+self._lebar)
    
    def __str__(self):
        return ("Panjang: "+str(self._panjang)
               +"\nLebar: "+str(self._lebar))