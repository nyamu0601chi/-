from qdrant_client import QdrantClient, models
client=QdrantClient(":memory:")
client.create_collection("demo",vectors_config=models.VectorParams(size=3,distance=models.Distance.COSINE))
client.upsert("demo",[models.PointStruct(id=1,vector=[1.,0.,0.]),models.PointStruct(id=2,vector=[0.,1.,0.])])
assert client.query_points("demo",query=[1.,0.,0.],limit=1).points[0].id==1
