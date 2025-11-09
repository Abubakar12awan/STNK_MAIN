b2_title="""<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.
---
### Keys and Descriptions
1. **`Title`**
    - **Extract**: The field labeled as `"TANDA BUKTI PELUNASAN KEWAJIBAN PEMBAYARAN"` is the title.
    - **If the Field is Present**: `"TANDA BUKTI PELUNASAN KEWAJIBAN PEMBAYARAN"`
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

b2_vehiclespecs="""<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.
    ---
    ### Keys and Descriptions
    1. **`MERK`**
        - **Extract**: This field is present on the top-left side of the document and is the first field. The vehicle model is in this field.
        - **If the Field is Present**: Return the vehicle model name as string.
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    2. **`TYPE`**
        - **Extract**: This field is present on the left side just below the `"MERK"` field and above the `"JENIS"` field. The vehicle model type is in this field.
        - **If the Field is Present**: Return the vehicle model type as string.
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    3. **`JENIS`**
        - **Extract**: This field is present on the left side below the `"TYPE"` field and above the `"Model"` field. The value in this represents the motor used in vehicle.
        - **If the Field is Present**: Return the motor type as string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    4. **`MODEL`**
        - **Extract**: This field is present on the left side below the `"JENIS"` field and above the `"TAHUN PEMBUATAN"` field. The value in this represents the model of motor.
        - **If the Field is Present**: Return the motor model as string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    5.  **`TAHUN PEMBUATAN`**
        - **Extract**: This field is present on the left side below the `"MODEL"` field and above the `"WARNA"` field. The value in this represents the production year in `YYYY` format.
        - **If the Field is Present**: Return the production year as string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    6.  **`WARNA`**
        - **Extract**: This field is present on the left side below the `"TAHUN PEMBUATAN"` field and above the `"NOMOR RANGKA/NIK/VIN"` field. The value in this field is the color of the vehicle.
        - **If the Field is Present**: Return the extracted color
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    7. **`NOMOR RANGKA/NIK/VIN`**
        - **Extract**: This field is present on the below the `"WARNA"` field. The value in this field holds the frame number of the vehicle. Its a 17 characters long alphanumeric string just below the `"WARNA"` field's text. e.g., 'MF3NE81DTPJ024935'
        - **If the Field is Present**: Return the frame number in string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    8. **`NOMOR MESIN`**
        - **Extract**: This field is present on the left side below the `"NOMOR RANGKA/NIK/VIN"` field and is the last field in the bottom-left of the document. The value in this field holds the engine number of the vehicle.
        - **If the Field is Present**: Return the engine number in string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    9. **`ISI SILINDER`**
        - **Extract**: This field is present in the right of the document infront of the `"TYPE"` field and above `"BAHAN BAKAR"` field. It represents the cylinder content like "00155".
        - **If the Field is Present**: Return the cylinder content as string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    10. **`BAHAN BAKAR`**
        - **Extract**: This field is present in the right of the document below the `"ISI SILINDER"` field and above the `"WARNA TNKB"` field. The value in this field holds the type of fuel for the vehicle.
        - **If the Field is Present**: Return the extracted fuel type
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    11. **`WARNA TNKB`**
        - **Extract**: This field is present in the right of the document below the `"BAHAN BAKAR"` field and above the `"TAHUN REGISTRASI"` field. The value in this field is the TNKB color.
        - **If the Field is Present**: Return the extracted TNKB color string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    12. **`TAHUN REGISTRASI`**
        - **Extract**: This field is present below the `"WARNA TNKB"` field and above the `"NOMOR BPKB"` field. The value in this holds the vehicle registration year in `YYYY` format.
        - **If the Field is Present**: Return the extracted year in string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    13. **`NOMOR BPKB`**
        - **Extract**: This field is present below the `"TAHUN REGISTRASI"` field and above the `"IDENT"` field. The value in this field holds the BPKS number.
        - **If the Field is Present**: Return the extracted number as string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    14. **`IDENT`**
        - **Extract**: This field is present below the `"NOMOR BPKS"` field and above the `"BERLAKU SAMPAI"` field. The value in this field holds the alphanumeric identity number.
        - **If the Field is Present**: Return extracted identity number as string
        - **If the Field is Present but No Value is Provided**: `"empty"`
        - **If the Field is Absent**: `"null"`
    15. **`BERLAKU SAMPAI`**
        - **Extract**: This field is present below the `"IDENT"` field and is the last field on the bottom right of the document. The value in this field holds the date in a box.
        - **If the Field is Present**: Return the extracted date as string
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
        "WARNA": "<string> OR empty OR null",
        "NOMOR RANGKA/NIK/VIN": "<string> OR empty OR null", 
        "NOMOR MESIN": "<string> OR empty OR null",
        "ISI SILINDER/HP": "<string> OR empty OR null",
        "BAHAN BAKAR": "<string> OR empty OR null",
        "WARNA TNKB": "<string> OR empty OR null",
        "TAHUN REGISTRASI": "<string> OR empty OR null",
        "NOMOR BPKB": "<string> OR empty OR null",
        "IDENT" : "<string OR empty OR null>",
        "BERLAKU SAMPAI": "<string> OR empty OR null"
    }
    ```
    ---
    First generate the reasoning and then the JSON output.

    ### Reasoning Process  
    For each key, explain your reasoning:  
    1. Indicate whether the field was present.  
    2. Justify the extracted value or the use of `"null"` or `"empty"` as per the conditions.
    """


b2_docnum="""<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed.  

---
### Keys and Descriptions  

1. **`NO`**  
    - **Extract**: A number present at the top of the document after the label `"No. :"`. It consists of 7-9 alphanumeric characters, typically at the top center. If no `"NO.:"` field is present, extract the standalone alphanumeric sequence.  
    - **If the Field is Present**: Return the corresponding string.  
    - **If the Field is Present but No Value is Provided**: `"empty"`  
    - **If the Field is Absent**: `"null"`  
    - **Asterisk Handling**:  
      - Preserve all asterisks (*) in their exact original position.  
      - If asterisks partially mask the value, retain the masked format exactly.  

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


b2_pokok= """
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



b2_sanksi= """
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

b2_jumlah="""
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


b2_address="""<image>\n**Instruction:**
Analyze the image to extract values for the specified keys. Use the detailed descriptions below to determine the correct value for each key. Handle missing or ambiguous data as instructed. Remember that all the extracted alphabets must be in `Upper Case`.
---
### Keys and Descriptions
21. **`ASAL DAERAH`**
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