from cnnClassifier import logger
from cnnClassifier.pipeline.ingestion_pipeline import DataIngestionPipeline


try: 
    logger.info(f">>>>>>>>> Data Ingestion Started <<<<<<<<")
    obj = DataIngestionPipeline()
    obj.main()
    logger.info(f">>>>>>>>> Data Ingestion Completed <<<<<<<<\n\nx=================x")
except Exception as e:
    logger.exception(e)
    raise e