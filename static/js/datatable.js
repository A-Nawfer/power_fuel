$(document).ready(function () {
    $('#datatable').DataTable();
});

$(document).ready(function () {
    $('#fsDatatable').DataTable({
        order: [[2, 'asc']],
    });
});

$(document).ready(function () {
    $('#requestsDatatable').DataTable({
        order: [[3, 'desc']],
    });
});

$(document).ready(function () {
    $('#fsReqDatatable').DataTable({
        order: [[4, 'desc']],
    });
});

$(document).ready(function () {
    $('#stationsList').DataTable({
        'paging'      : true,
        'lengthChange': false,
        'searching'   : true,
        'ordering'    : true,
        'info'        : false,
        'autoWidth'   : false
      });
});