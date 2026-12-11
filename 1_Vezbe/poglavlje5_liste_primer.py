brojevi_indeksa = []

def unesi():
	broj_indeksa = input("\nUnesite broj indeksa: ")

	if (len(broj_indeksa) == 0):
		print("\nNiste uneli broj indeksa!")
	else:
		if (broj_indeksa in brojevi_indeksa):
			print("\nTaj broj indeksa je vec unet!")
		else:
			brojevi_indeksa.append(broj_indeksa)

def ispisi():
	if (len(brojevi_indeksa) == 0):
		print("\nLista je prazna!")
	else:
		print("\nBrojevi indeksa:")
		for i in range(0, len(brojevi_indeksa), 1):
			print(brojevi_indeksa[i])

def izmeni():
	stari_broj_indeksa = input("\nUnesite stari broj indeksa: ")

	if (len(stari_broj_indeksa) == 0):
		print("\nNiste uneli stari broj indeksa!")
	else:
		if (stari_broj_indeksa not in brojevi_indeksa):
			print("\nTaj broj indeksa ne postoji!")
		else:
			novi_broj_indeksa = input("Unesite novi broj indeksa: ")

			if (len(novi_broj_indeksa) == 0):
				print("\nNiste uneli novi broj indeksa!")
			else:
				# indeks_liste = 0
				# for i in range(0, len(brojevi_indeksa), 1):
					# if (stari_broj_indeksa == brojevi_indeksa[i]):
						# indeks_liste = i
						# break
				indeks_liste = brojevi_indeksa.index(stari_broj_indeksa)
				brojevi_indeksa[indeks_liste] = novi_broj_indeksa

def obrisi():
	broj_indeksa = input("\nUnesite broj indeksa: ")

	if (len(broj_indeksa) == 0):
		print("\nNiste uneli broj indeksa!")
	else:
		if (broj_indeksa not in brojevi_indeksa):
			print("\nTaj broj indeksa ne postoji!")
		else:
			brojevi_indeksa.remove(broj_indeksa)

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