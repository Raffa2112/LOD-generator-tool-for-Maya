from maya import cmds




print("-------------------------------------------------------------------------------------------")

    

bbox = cmds.exactWorldBoundingBox( 'woodenCrate_6')

print ('Bounding box of ranges from: %f' % bbox[0], ', %f' % bbox[1], ', %f' % bbox[2])

print (' to %f' % bbox[3], ', %f' % bbox[4], ', %f' % bbox[5])