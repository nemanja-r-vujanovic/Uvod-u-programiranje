objasnjenja = {}

def unesi():
	kljuc = input("\nUnesite kljuc: ")

	if (len(kljuc) == 0):
		print("\nNiste uneli kljuc!")
	else:
		if (kljuc in objasnjenja):
			print("\nTaj kljuc je vec unet!")
		else:
			vrednost = input("Unesite vrednost: ")

			if (len(vrednost) == 0):
				print("\nNiste uneli vrednost!")
			else:
				objasnjenja[kljuc] = vrednost

def ispisi():
	if (len(objasnjenja) == 0):
		print("\nRecnik je prazan!")
	else:
		print("\nKljuc: Vrednost")
		for kljuc in objasnjenja.keys():
			print(f"{kljuc}: {objasnjenja[kljuc]}")

def izmeni():
	kljuc = input("\nUnesite kljuc: ")

	if (len(kljuc) == 0):
		print("\nNiste uneli kljuc!")
	else:
		if (kljuc not in objasnjenja):
			print("\nTaj kljuc ne postoji!")
		else:
			nova_vrednost = input("Unesite novu vrednost: ")

			if (len(nova_vrednost) == 0):
				print("\nNiste uneli novu vrednost!")
			else:
				objasnjenja[kljuc] = nova_vrednost

def obrisi():
	kljuc = input("\nUnesite kljuc: ")

	if (len(kljuc) == 0):
		print("\nNiste uneli kljuc!")
	else:
		if (kljuc not in objasnjenja):
			print("\nTaj kljuc ne postoji!")
		else:
			del objasnjenja[kljuc]

while (True):
	print("-" * 50)
	print("0 - Izlaz")
	print("1 - Unos")
	print("2 - Ispis")
	print("3 - Izmena")
	print("4 - Brisanje")
	print("-" * 50)

	opcija = int(input("Odaberite opciju iz menija (0-4): "))

	if (opcija < 0 or opcija > 4):
		print("\nUneli ste opciju van opsega (0-4)!")
	else:
		if (opcija == 0):
			print("\nIzlaz iz programa...")
			break
		elif (opcija == 1):
			unesi()
		elif (opcija == 2):
			ispisi()
		elif (opcija == 3):
			izmeni()
		elif (opcija == 4):
			obrisi()

print("-" * 50)
input("Pritisnite Enter za izlaz...")