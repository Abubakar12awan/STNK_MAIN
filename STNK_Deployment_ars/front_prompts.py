f_title= """<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.
---
### Keys and Descriptions
1. **`Title`**
    - **Extract**: The field labeled as `"Surat Tanda Nomor Kendaraan Bermotor"` is the title.
    - **If the Field is Present**: `"Surat Tanda Nomor Kendaran Bermotor"`
    - **If the Field is Absent**: `"null"`
2. **`NO`**
    - **Extract**: A number present at the top of the document after the label `"No. :"`. It consists of 7-9 alphanumeric characters, typically at the top center. If no `"NO.:"` field is present, extract the standalone alphanumeric sequence.  
    - **If the Field is Present**: Return the corresponding string.  
    - **If the Field is Present but No Value is Provided**: `"empty"`  
    - **If the Field is Absent**: `"null"`  
---
### Output Format
```json
{
    "Title": "<string> OR empty OR null",
    "NO": "<string> OR empty OR null"
}
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.

"""

f_names= """<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed. Remember that all the extracted alphabets must be in `Upper Case`.
---
1. **`NOMOR REGISTRASI`**
    - **Extract**: The value of the label `"NOMOR REGISTRASI"` written in the document. It tells the registration number of the vehicle.
    - **If the Field is Present**: Extract the value.
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
2. **`NAMA PEMILIK`**
    - **Extract**: This field has the name of the owner present in this field. This field is present below the `"NOMOR REGISTRASI"` field.
    - **If the Field is Present**: Return the extracted name
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
3. **`ALAMAT`**
    - **Extract**: This field is present below the `"NAMA PEMILIK"` field. This field holds the address of the person. The address can be in one or sometimes in 2-3 lines.
    - **If the Field is Present**: Return the extracted address
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
4. **`NIK/TDP/NIB/KITAS/KITAP`**
    - **Extract**: This field is present in front of the `"NAMA PEMILIK"` field. The value in this field holds the NIK number.
    - **If the Field is Present**: Return the NIK number in string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
---
### Output Format
```json
{
    "NOMOR REGISTRASI": "<string> OR empty OR null",
    "NAMA PEMILIK": "<string> OR empty OR null",
    "ALAMAT": "<string> OR empty OR null",
    "NIK/TDP/NIB/KITAS/KITAP":  "<string> OR empty OR null"
}
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.

"""

f_vehiclemodel= """<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.
---
### Keys and Descriptions
1. **`MERK`**
    - **Extract**: This field is present with `"MERK"` heading. The vehicle model is in this field. It is present above the "Type" field.
    - **If the Field is Present**: Return the vehicle model name.
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
2. **`TYPE`**
    - **Extract**: This field is present below the `"MERK"` field and above the `"Jenis"` field.. The vehicle type is in this field.  
    - **If the Field is Present**: Return the vehicle type
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
3. **`JENIS`**
    - **Extract**: This field is present below the `"TYPE"` field and above the `"Model"` field. The value in this represents the motor used.
    - **If the Field is Present**: Return the motor type
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
4. **`MODEL`**
    - **Extract**: This field is present below the `"JENIS"` field and above the `"TAHUN PEMBUATAN"` field. The value in this represents the model of the motor used.
    - **If the Field is Present**: Return the model of the motor
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
5. **`TAHUN PEMBUATAN`**
    - **Extract**: This field is present below the `"MODEL"` field and above the `"ISI SILINDER / DAYA LISTRIK"` field. The value in this represents the production year of the vehicle in YYYY format.
    - **If the Field is Present**: Return the production year
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
6. **`ISI SILINDER / DAYA LISTRIK`**
    - **Extract**: This field is present below the `"TAHUN PEMBUATAN"` field and above the `"NOMOR RANGKA"` field. The value in this represents the cylinder power in integers.
    - **If the Field is Present**: Return the integers next to this field
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
7. **`NOMOR RANGKA`**
    - **Extract**: This field is present below the `"ISI SILINDER / DAYA LISTRIK"` field and above the `"NOMOR MESIN"` field. The value in this field holds the frame number of the  vehicle.
    - **If the Field is Present**: Return the frame number in string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
8. **`NOMOR MESIN`**
    - **Extract**: This field is present below the `"NOMOR RANGKA"` field. The value in this field holds the engine number of the vehicle.
    - **If the Field is Present**: Return the engine number in string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
---
### Output Format
```json
{
    "MERK": "<string> OR empty OR null",
    "TYPE": "<string> OR empty OR null",
    "JENIS": "<string> OR empty OR null",
    "MODEL": "<string> OR empty OR null",
    "TAHUN PEMBUATAN": "<string> OR empty OR null",
    "ISI SILINDER / DAYA LISTRIK": "<string> OR empty OR null",
    "NOMOR RANGKA": "<string> OR empty OR null",
    "NOMOR MESIN": "<string> OR empty OR null"    
}
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.

"""

f_vehiclespecs = """<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.
---
### Keys and Descriptions
1. **`WARNA`**
    - **Extract**: The value in this field is the color of the vehicle written as string.
    - **If the Field is Present**: Return the extracted color
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
2. **`BAHAN BAKAR`**
    - **Extract**: This field is present below the `"WARNA"` field and above the `"WARNA TNKB"` field. The value in this field holds the type of fuel for the  vehicle.
    - **If the Field is Present**: Return the extracted fuel type
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
3. **`WARNA TNKB`**
    - **Extract**: This field is present below the `"BAHAN BAKAR"` field and above the `"TAHUN REGISTRASI"` field. The value in this field is the TNKB color.
    - **If the Field is Present**: Return the extracted TNKB color
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
4. **`TAHUN REGISTRASI`**
    - **Extract**: This field is present below the `"WARNA TNKB"` field and above the `"NOMOR BPKB"` field. The value in this field hold the registration year of the vehicle in YYYY.
    - **If the Field is Present**: Return the extracted year
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
5. **`NOMOR BPKB`**
    - **Extract**: This field is present in below the `"TAHUN REGISTRASI"` field. The value in this field hold the vehicle registration certificate number.
    - **If the Field is Present**: Return the extracted certificate number in string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
6. **`KODE LOKASI`**
    - **Extract**: This field is present below the `"NOMOR BPKB"` field or in some documents, it is absent.
    - **If the Field is Present**: Return the extracted location code
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
7. **`NO URUT PENDAFTARAN`**
    - **Extract**: This field is present in the middle of the document below the `"KODE LOKASI"` field or in some documents, it is present in the middle below the `"NOMOR BPKB"` field. The value in this field holds the registration sequence number.
    - **If the Field is Present**: Return the extracted registration sequence number
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
8. **`BERLAKU SAMPAI`**
    - **Extract**: This field is present below the `"NO URUT PENDAFTARAN"` field or in some documents, it is absent.
    - **If the Field is Present**: Return the extracted expiry date
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
9. **`QR CODE`**
    - **Extract**: If a QR Code is present in image, extract the code string that it holds. 
    - **If the Field is Present**: Return the QR Code number in the string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: If the QR Code in the middle is not present then return `"null"`
---
### Output Format
```json
{
    "WARNA": "<string> OR empty OR null",
    "BAHAN BAKAR": "<string> OR empty OR null",
    "WARNA TNKB": "<string> OR empty OR null",
    "TAHUN REGISTRASI": "<string> OR empty OR null",
    "NOMOR BPKB": "<string> OR empty OR null",
    "KODE LOKASI": "<string> OR empty OR null",
    "NO URUT PENDAFTARAN": "<string> OR empty OR null",
    "BERLAKU SAMPAI": "<string> OR empty OR null",
    "QR CODE": "<string> OR empty OR null" 
}
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.

"""    

f_date= """<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.
---
### Keys and Descriptions
**`Tempat - Tanggal`**
    - **Extract**: The city name and the date in this format: `"CITY, DD MMM YYYY"`. Even if city or date is not present at the same time; extract either which is present.
    - **If the Field is Present**: Return the City and Date from the document's top right.
    - **If the Field is Absent**: `"null"`
---
### Output Format
```json
{
    "Tempat - Tanggal": "<string> OR null",
}
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.

"""

f_kode= """<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.
---
### Keys and Descriptions
1. **`KODE LOKASI`**
    - **Extract**: The value in this field holds the location code.
    - **If the Field is Present**: Return the extracted location code
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
2. **`BERLAKU SAMPAI`**
    - **Extract**: The value in this field holds the license's expiration date in a box.
    - **If the Field is Present**: Return the extracted expiry date
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
---
### Output Format
```json
{
    "KODE LOKASI": "<string> OR empty OR null",
    "BERLAKU SAMPAI": "<string> OR empty OR null"
}
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.

"""