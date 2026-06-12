from hash import hash

blockChain = []

genesisBlock = hash("Time Bomb", ["Made by Melissa","Made by Jushua","Made by Aljon"])
second_Block = hash(genesisBlock.block_hash,["order by Estilo","Order By Archie", "Order By Kent"])
third_Block = hash(second_Block.block_hash,["order by Estilo","Order  trump", "Order By biden"])


print("This is The First Block: ",genesisBlock.block_hash)
print("This is the Second Block: ",second_Block.block_hash)
print("This is the Third Block: ",third_Block.block_hash)
