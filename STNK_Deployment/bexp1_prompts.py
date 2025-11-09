b1_title="""<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.
---
### Keys and Descriptions
1. **`Title`**
    - **Extract**: The field labeled as `"Surat Ketetapan Kewajiban Pembayaran PKB/BBNKB, SWDKLLJ DAN PNBP"` is the title.
    - **If the Field is Present**: `"Surat Ketetapan Kewajiban Pembayaran PKB/BBNKB, SWDKLLJ DAN PNBP"`
    - **If the Field is Absent**: `"null"`
2. **`NOMOR REGISTRASI`**
    - **Extract**: This field is the first field labeled as `NOMOR POLISI`in a table on top of the document below the `"Title"` field. It tells the registration number of the vehicle.
    - **If the Field is Present**: Return the registration number as string.
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: If the QR Code in the middle is not present then return `"null"`
3.  **`NAMA PEMILIK`**
    - **Extract**: This field has the name of the owner present in this field. This field is present below the `"NOMOR REGISTRASI"` field and above the `"ALAMAT"` field in table.
    - **If the Field is Present**: Return the extracted name
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
4. **`ALAMAT`**
    - **Extract**: This field is present below the `"NAMA PEMILIK"` field in table.  This field holds the address of the person. First check if the address is present in one line or two-three lines. Then do the extraction. 
    - **If the Field is Present**: Return the extracted address
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`

---

### Output Format
```json
{
    "Title": "<string> OR null",
    "NOMOR REGISTRASI": "<string> OR empty OR null",
    "NAMA PEMILIK": "<string> OR empty OR null",
    "ALAMAT": "<string> OR empty OR null"
}
```
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.
"""





b1_vehiclespecs="""<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.
---
### Keys and Descriptions
1. **`MERK/TYPE`**
    - **Extract**: This field is present on the left side of the document and is the first field. The vehicle model and type is in this field.
    - **If the Field is Present**: Return the vehicle model name and type as string.
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
2. **`JENIS/MODEL`**
    - **Extract**: This field is present on the left side below the `"MERK/TYPE"` field and above the `"TAHUN PEMBUATAN/PERAKITAN"` field and on left of `"BAHAN BAKAR"` field. The value in this represents the motor used and the model of motor.
    - **If the Field is Present**: Return the motor type and its model as string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
3.  **`TAHUN PEMBUATAN/PERAKITAN`**
    - **Extract**: This field is present on the left side below the `"JENIS/MODEL"` field and above the `"WARNA KB"` field. The value in this represents the production year and assembly years of the vehicle in `YYYY/YYYY` format.
    - **If the Field is Present**: Return the production and assembly years as string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
4.  **`WARNA KB`**
    - **Extract**: This field is present on the left side below the `"TAHUN PEMBUATAN/PERAKITAN"` field and above the `"ISI SILINDER/HP"` field. The value in this field is the color of the vehicle.
    - **If the Field is Present**: Return the extracted color
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
5. **`ISI SILINDER/HP`**
    - **Extract**: This field is present on the left side below the `"WARNA KB"` field and above the `"NOMOR RANGKA"` field. The value in this represents the cylinder power in cc.
    - **If the Field is Present**: Return the cylinder content as string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
6. **`NOMOR RANGKA/NIK`**
    - **Extract**: This field is present on the left side below the `"ISI SILINDER/HP"` field and above the `"NOMOR MESIN"` field. The value in this field holds the frame number of the vehicle.
    - **If the Field is Present**: Return the frame number in string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
7. **`NOMOR MESIN`**
    - **Extract**: This field is present on the left side below the `"NOMOR RANGKA/NIK"` field or in some documents it is below the `"NOMOR RANGKA/NIK/PIN"` field, and above the `"NO BPKB"` field. The value in this field holds the engine number of the vehicle.
    - **If the Field is Present**: Return the engine number in string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
8. **`NO BPKB`**
    - **Extract**: This field is present on the bottom left side below the `"NOMOR MESIN"` field and above the `"BERLAKU S/D"` field. The value in this field holds the BPKB number of the vehicle like "U02608001". Do not pick the timestamp like "[14:25:56#25-10-2023....#Rp.]".
    - **If the Field is Present**: Return the BPKB number in string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
9. **`BERLAKU S/D`**
    - **Extract**: This field is present on the bottom left side below the `"NO BPKB"` field or in some documents it is in the bottom-right, below the `"IDENT"` field. The value in this field holds the license's expiration date in a box labeled as `BERLAKU SEMPAI`.
    - **If the Field is Present**: Return the extracted expiry date
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
10. **`BAHAN BAKAR`**
    - **Extract**: This field is present in the right of the document in front of the `"JENIS/MODEL"` field or in some documents, it is in the right below the `"WARNA TNKB"` field. The value in this field holds the type of fuel for the vehicle.
    - **If the Field is Present**: Return the extracted fuel type
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
11. **`WARNA TNKB`**
    - **Extract**: This field is present in the right of the document below the `"BAHAN BAKAR"` field or in some documents, it is in the right below the `"NO BPKB"` field. The value in this field is the TNKB color.
    - **If the Field is Present**: Return the extracted TNKB color string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
12.  **`KEPEMILIKAN KE`**
    - **Extract**: This field is present in the right of the document below the `"WARNA TNKB"` field or in some documents, it is in the right below the `"KODE LOKASI"` field. The value in this field represents the ownership. The value is six character long something like `1:1,75` in.
    - **If the Field is Present**: Return the extracted string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
13. **`NO REGISTRASI LAMA`**
    - **Extract**: This field is present in the right of the document below the `"KEPEMILIKAN KE"` field and above the `"KODE NJKB"` field. The value in this field is the old registration number of vehicle. It is mostly empty but if it has a value that value is like this `B 3531 PXC`.
    - **If the Field is Present**: Return the extracted registration number
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
14. **`KODE NJKB`**
    - **Extract**: This field is present in the right of the document below the `"NO REGISTRASI LAMA"` field and it is the last field in the bottom-right. The value in this field is the NJKB code.
    - **If the Field is Present**: Return the extracted NJKB code as string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`

---

### Output Format
```json
{
    "MERK/TYPE": "<string> OR empty OR null",
    "JENIS/MODEL": "<string> OR empty OR null",
    "TAHUN PEMBUATAN/PERAKITAN": "<string> OR empty OR null",
    "WARNA KB": "<string> OR empty OR null",
    "ISI SILINDER/HP": "<string> OR empty OR null",
    "NOMOR RANGKA/NIK": "<string> OR empty OR null", 
    "NOMOR MESIN": "<string> OR empty OR null",
    "NO BPKB": "<string> OR empty OR null",
    "BERLAKU S/D": "<string> OR empty OR null",
    "BAHAN BAKAR": "<string> OR empty OR null",
    "WARNA TNKB": "<string> OR empty OR null",
    "KEPEMILIKAN KE": "<string> OR empty OR null",
    "NO REGISTRASI LAMA": "<string> OR empty OR null",
    "KODE NJKB" : "<string OR empty OR null>"
}
```
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.
"""




b1_docnum="""<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.  

---
### Keys and Descriptions  

1. **`NO`**  
    - **Extract**: A number present at the top of the document after the label `"No. :"`. It consists of 7-9 alphanumeric characters, typically at the top center. If no `"NO.:"` field is present, extract the standalone alphanumeric sequence.  
    - **If the Field is Present**: Return the corresponding string.  
    - **If the Field is Present but No Value is Provided**: `"empty"`  
    - **If the Field is Absent**: `"null"`  

2. **`NO. URUT`**  
    - **Extract**: The first value in the table below the `"NO"` field. It follows a format like `000526 Z16`. There is some text written in front of its row outside the table; **append this to the extracted value**. Do not append `"SAMSAT Provinsi DKI JAKARTA"`.  
    - **If the Field is Present**: Return the extracted `NO. URUT` value.  
    - **If the Field is Present but No Value is Provided**: `"empty"`  
    - **If the Field is Absent**: `"null"`  
    - **Asterisk Handling**:  
      - Preserve all asterisks (*) exactly as they appear.  
      - Maintain the precise positioning of asterisks within the original value.  
      - Do not replace or modify asterisks under any circumstances.  
    - **Additional Rule**:  
      - Append any visible text near the row outside the table (e.g., `"DISC(63210%)"`) to the extracted value.  
      - **Extract the row till the end of the line of the document**: Include the text outside the rows as well.

3. **`NO. KOHIR`**  
    - **Extract**: The second value in the table, located below `"NO. URUT"`. This includes the KOHIR number and district name (e.g., `"CILEDUG"`). Any text written in front of its row outside the table should be appended. Do not append `"SAMSAT Provinsi DKI JAKARTA"`.  
    - **If the Field is Present**: Return the extracted KOHIR number and district name.  
    - **If the Field is Present but No Value is Provided**: `"empty"`  
    - **If the Field is Absent**: `"null"`  
    - **Asterisk Handling**:  
      - If asterisks are present, preserve them EXACTLY as shown in the original document.  
      - Maintain the complete original formatting, including any asterisk placements.  
    - **Additional Rule**:  
      - Append any visible text near the row outside the table (e.g., `"CILEDUG"`) to the extracted value.  
      - **Extract the row till the end of the line of the document**: Include the text outside the rows as well.

4. **`NIK/NO. HP`**  
    - **Extract**: The third value in the table, located below `"NO. KOHIR"`. This includes either the `NIK` number or phone number, along with a district name if present (e.g., `"BARU"`). Any text written in front of its row outside the table should be appended. Do not append `"SAMSAT Provinsi DKI JAKARTA"`.  
    - **If the Field is Present**: Return the extracted numbers and district name.  
    - **If the Field is Present but No Value is Provided**: `"empty"`  
    - **If the Field is Absent**: `"null"`  
    - **Asterisk Handling**:  
      - Capture and preserve ALL asterisks (*) in their ORIGINAL position.  
      - Do not alter or replace any asterisks masking the original value.  
      - Ensure the extracted value maintains the exact original masking pattern.  
    - **Additional Rule**:  
      - Append any visible text near the row outside the table (e.g., `"P.U."`) to the extracted value.  
      - **Extract the row till the end of the line of the document**: Include the text outside the rows as well.

---
### Output Format  

```json
{
    "NO": "<string> OR empty OR null",
    "NO. URUT": "<string> OR empty OR null",
    "NO. KOHIR": "<string> OR empty OR null",
    "NIK": "<string> OR empty OR null"
}

    ---
    First generate the reasoning and then the JSON output.

    ### Reasoning Process  
    For each key, explain your reasoning:  
    1. Indicate whether the field was present.  
    2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.
    3. Explain how asterisks or masked values were handled.
"""



b1_pokok= """
Convert this table into JSON. Some cells have `0` as value in them. I NEED ALL THE ROWS EVEN IF THE VALUES ARE `0`s.
I need data for all of them. If a row is empty, extract the value as `EMPTY` not `0` BUT, if a row has `0` as value in it; then extract it as `0` and not `EMPTY`.
---
## Output Format:
```json
{
    "table_values": List[str]
}
```
## Example Output:
json
{
    "table_values": [
        "0",
        "635.400",
        "105.000",
        "100.000",
        "60.000",
        "900.400"
    ]
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"empty"` as per the conditions.
"""



b1_sanksi= """
Convert this table into JSON. Some cells have `0` as value in them. I NEED ALL THE ROWS EVEN IF THE VALUES ARE `0`s.
I need data for all of them. If a row is empty, extract the value as `EMPTY` not `0` BUT, if a row has `0` as value in it; then extract it as `0` and not `EMPTY`.
---
## Output Format:
```json
{
    "table_values": List[str]
}
```
## Example Output:
json
{
    "table_values": [
        "0",
        "635.400",
        "105.000",
        "100.000",
        "60.000",
        "900.400"
    ]
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"empty"` as per the conditions.
"""

b1_jumlah="""
Convert this table into JSON. Some cells have `0` as value in them. I NEED ALL THE ROWS EVEN IF THE VALUES ARE `0`s.
I need data for all of them. If a row is empty, extract the value as `EMPTY` not `0` BUT, if a row has `0` as value in it; then extract it as `0` and not `EMPTY`.
---
## Output Format:
```json
{
    "table_values": List[str]
}
```
## Example Output:
json
{
    "table_values": [
        "0",
        "635.400",
        "105.000",
        "100.000",
        "60.000",
        "900.400"
    ]
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"empty"` as per the conditions.
"""

b1_address="""<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed. Remember that all the extracted alphabets must be in `Upper Case`.
---
### Keys and Descriptions
1. **`ASAL DAERAH`**
    - **Extract**: This field is present in the the document. The value in this field is the regional origin in a lined box and is like `SAMSAT Provinsi DKI JAKARTA`.
    - **If the Field is Present**: Return the extracted regional origin as string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
---
### Output Format
```json
{
     "ASAL DAERAH": "<string> OR empty OR null"
}

```
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.
"""

b1_utable="""<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed. Remember that all the extracted alphabets must be in `Upper Case`.
---
### Keys and Descriptions
1. **`DITETAPKAN TANGGAL`**
    - **Extract**: this is the first field on the left-side of the document. `DITETAPKAN TANGGAL` is the first field .This field is located on left of `"PENAKSIR PAJAK" The value of this field is a date in a box.
    - **If the Field is Present**: Return the extracted date as string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
2. **`PENAKSIR PAJAK`**
    - **Extract**: This is the second field in the middle of the document. `PENAKSIR PAJAK` is the second field. This field is located on just right of `"DITETANPKAN TANGGAL"` and on left of `"KASIR"`. The value is under it in rectangle.
    - **If the Field is Present**: Return the extracted determination as string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
3. **`KASIR`**
    - **Extract**: This is the third field in the right-side of the document. `KASIR` is the third field. This field is located on right of the `PENAKSIR PAJAK` field.
    - **If the Field is Present**: Return the extracted string
    - **If the Field is Present but No Value is Provided**: `"empty"`
    - **If the Field is Absent**: `"null"`
---
### Output Format
```json
{
    "DITETAPKAN TANGGAL": "<string> OR empty OR null",
    "PENETAPAN": "<string> OR empty OR null",
    "KASIR": "<string> OR empty OR null"
}

```
---
First generate the reasoning and then the JSON output.

### Reasoning Process  
For each key, explain your reasoning:  
1. Indicate whether the field was present.  
2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.
"""