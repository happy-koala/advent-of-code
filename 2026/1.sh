#!/usr/bin/env bash

file="$1"

counts=$(sort -n "$file" | uniq -c)

most=$(echo "$counts" | sort -k1,1nr -s | head -n 3 | awk '{print $2}')
least=$(echo "$counts" | sort -k1,1n -s | head -n 3 | awk '{print $2}')

product_most=1
for id in $most; do
    product_most=$((product_most * id))
done

product_least=1
for id in $least; do
    product_least=$((product_least * id))
done

echo "product of the three most common IDs [$(echo $most)]: $product_most"
echo "product of the three least common IDs [$(echo $least)]: $product_least"

