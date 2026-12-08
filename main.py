from cnnClassifier import logger
from cnnClassifier.pipeline.ingestion_pipeline import DataIngestionPipeline
from cnnClassifier.pipeline.prepare_base_model_pipeline import PrepareBaseModelTrainingPipeline
from cnnClassifier.pipeline.model_training import ModelTrainingPipeline


try: 
    logger.info(f">>>>>>>>> Data Ingestion Started <<<<<<<<")
    obj = DataIngestionPipeline()
    obj.main()
    logger.info(f">>>>>>>>> Data Ingestion Completed <<<<<<<<\n\nx=================x")
except Exception as e:
    logger.exception(e)
    raise e


try: 
    logger.info(f"**********************")
    logger.info(f">>>>>>>>> Prepare for Base Model Started <<<<<<<<<<<")
    obj = PrepareBaseModelTrainingPipeline()
    obj.main()
    logger.info(f">>>>>>>>>>>> Base model preparation completed <<<<<<<<<<<<<\n\nx==============================x")
except Exception as e:
    logger.exception(e)
    raise e


try:
    logger.info("*******************")
    logger.info(">>>>>>>>>>>>>>>> Model Training Startes <<<<<<<<<<<<<<<<<")
    obj = ModelTrainingPipeline()
    obj.main()
    logger.info(">>>>>>>>>>>>>>>>>> Model Training Completed <<<<<<<<<<<<<<<<<")
except Exception as e:
    logger.exception(e)
    raise e