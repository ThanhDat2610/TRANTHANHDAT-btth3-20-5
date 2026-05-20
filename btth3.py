invoice_amount = int(
    input("Nhap tong so hoa don trong ca: ")
)

max_invoice = 0

min_invoice = 0


for i in range(1, invoice_amount + 1):

    invoice_value = int(
        input(f"Nhap gia tri hoa don thu {i}: ")
    )

    if i == 1:

        max_invoice = invoice_value
        min_invoice = invoice_value

    else:

        if invoice_value > max_invoice:

            max_invoice = invoice_value

        if invoice_value < min_invoice:

            min_invoice = invoice_value


print("\nKET QUA THONG KE")

print("Hoa don lon nhat :", max_invoice)

print("Hoa don nho nhat :", min_invoice)