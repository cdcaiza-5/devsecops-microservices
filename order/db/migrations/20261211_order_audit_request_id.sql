-- Ejecutar una sola vez sobre una order_db anterior al issue #11.
-- La base debe estar seleccionada: mysql ... order_db < migration.sql

ALTER TABLE order_audit
    ADD COLUMN request_id VARCHAR(64) NULL COMMENT 'X-Request-Id de la petición HTTP' AFTER app_user_id,
    ADD INDEX idx_order_audit_request_id (request_id);

DROP TRIGGER IF EXISTS trg_orders_after_insert;
DROP TRIGGER IF EXISTS trg_orders_after_update;

DELIMITER //

CREATE TRIGGER trg_orders_after_insert
AFTER INSERT ON orders
FOR EACH ROW
BEGIN
    INSERT INTO order_audit (order_id, operation, detail, db_account, app_user_id, request_id)
    VALUES (NEW.id, 'INSERT', CONCAT('status=', NEW.status), USER(),
            UNHEX(REPLACE(NULLIF(@app_user_id, ''), '-', '')), NULLIF(@app_request_id, ''));
END //

CREATE TRIGGER trg_orders_after_update
AFTER UPDATE ON orders
FOR EACH ROW
BEGIN
    IF NOT (NEW.status <=> OLD.status) OR NOT (NEW.deleted_at <=> OLD.deleted_at)
       OR NOT (NEW.observations <=> OLD.observations) THEN
        INSERT INTO order_audit (order_id, operation, detail, db_account, app_user_id, request_id)
        VALUES (NEW.id, 'UPDATE',
                CONCAT('status=', OLD.status, '->', NEW.status,
                       IF(NEW.deleted_at IS NOT NULL AND OLD.deleted_at IS NULL, ' (eliminado)', '')),
                USER(), UNHEX(REPLACE(NULLIF(@app_user_id, ''), '-', '')), NULLIF(@app_request_id, ''));
    END IF;
END //

DELIMITER ;
