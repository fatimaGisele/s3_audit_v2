import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

def list_buckets():
    response = s3.list_buckets()
    return response.get("Buckets",[])

def versioning(name):
    version = s3.get_bucket_versioning(Bucket = name)
    return version.get("Status","Disabled")

def public_access_block(name):
    try:
        public_access_block = s3.get_public_access_block(Bucket = name)
        return public_access_block["PublicAccessBlockConfiguration"]
    except ClientError:
        return None

def ev_risk(v, pab):
    risk_score = 0

    if v != "Enabled":
        risk_score += 1

    if pab ==None:
        risk_score +=2
    elif not all(pab.values()):
        risk_score += 1

    if risk_score >=2:
        return "HIGH"
    elif risk_score == 1:
        return "MEDIUM"
    return "LOW"


    

    
def main():
    buckets = list_buckets()
    for b in buckets:
        name = b["Name"]
        v = versioning(name)
        pab = public_access_block(name)
        risk = ev_risk(v, pab)
        print(f"bucket {name}")
        print(f"versioning {v}")
        print(f"public access {pab}")
        print(f"riesgo {risk}")


if __name__ == "__main__":
    main()

