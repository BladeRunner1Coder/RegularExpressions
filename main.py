from pprint import pprint
import csv
import re


with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)
pprint(contacts_list)


def replace(number):
  phone_pattern = r"(\+7|8)\s*\(?(\d{3})\)?\s*-?(\d{3})-?(\d{2})-?(\d{2})"
  replacement_pattern = r"+7(\2)\3-\4-\5"
  if "доб" in number:
    phone_pattern = r"(\+7|8)\s*\(?(\d{3})\)\s*-?(\d{3})-?(\d{2})-?(\d{2})\s*\(?(доб\.)?\s*(\d{4})?\)?"
    replacement_pattern = r"+7(\2)\3-\4-\5 \6\7"
  new_number = re.sub(phone_pattern, replacement_pattern, number)
  return new_number


corrected_contacts = []
for row in contacts_list:
  corrected_raw = []
  fio = " ".join(row[:3]).split()
  while len(fio) < 3:
    fio.append("")
  phone = replace(row[5])
  all_info = fio + row[3:5] + [phone] + [row[6]]
  corrected_contacts.append(all_info)

united_contacts_dict = {}
for row in corrected_contacts:
  fi = tuple(row[:2])
  if fi not in united_contacts_dict:
    united_contacts_dict[fi] = list(row)
  else:
    for i, val in enumerate(row):
      if val and not united_contacts_dict[fi][i]:
        united_contacts_dict[fi][i] = val

united_contacts = list(united_contacts_dict.values())

with open("phonebook.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  datawriter.writerows(united_contacts)