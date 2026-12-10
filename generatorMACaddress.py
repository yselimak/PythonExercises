import random

print("1- Sony\n"
      "2- Hp\n"
      "3- Casper\n"
      "4- Apple\n")
user_hardware = int(input("welcome sir! which hardware you are use? enter number: \n"))



#MAC address: 00:1A:2B:3C:4D:5E
hexadecimal_list = ['0','1','2','3','4','5','6','7','8','9','A','B','C','D','E','F']
#hexadecimal listesi ile mac adresteki karakterler buradan çekilecek
new_mac_address = ""
mac_list = []

#markaların kimliği olan ilk 6 hane
hardware_address_list = {1: "FA:00:1B",2:"00:1E:D4",3:"A7:00:1C",4:"04:D0:E5"}

temp = 3
while(temp != 0): #kalan 6 hanenin üretildiği yer
    new_mac_address+=hexadecimal_list[random.randint(0, 15)]
    new_mac_address+=hexadecimal_list[random.randint(0, 15)]
    new_mac_address+=":"
    temp-=1


#print(f"\nyour new MAC address: {new_mac_address}")
print(f"\nyour new MAC address: {hardware_address_list[user_hardware]+":"+new_mac_address}\n")
mac_list.append(hardware_address_list[user_hardware]+":"+new_mac_address)

for mac in mac_list:
    print(mac)




